import taichi as ti
from config import *

vec3 = ti.types.vector(3, ti.f32)

@ti.dataclass
class Ray:
    origin: vec3
    dir: vec3

@ti.func
def ray_intersect_sphere(ray: Ray, center: vec3, r: ti.f32) -> ti.f32:
    INF = ti.f32(1e10)
    oc = ray.origin - center
    a = ray.dir.dot(ray.dir)
    b = 2.0 * oc.dot(ray.dir)
    c = oc.dot(oc) - r * r
    disc = b * b - 4 * a * c
    t = INF
    if disc >= 0.0:
        sqrt_d = ti.sqrt(disc)
        t1 = (-b - sqrt_d) / (2.0 * a)
        t2 = (-b + sqrt_d) / (2.0 * a)
        if t1 > 1e-4:
            t = t1
        elif t2 > 1e-4:
            t = t2
    return t

@ti.func
def ray_intersect_cone(ray: Ray, top: vec3, base_y: ti.f32, base_r: ti.f32) -> ti.f32:
    INF = ti.f32(1e10)
    t_min = INF
    ox, oy, oz = ray.origin
    dx, dy, dz = ray.dir
    k = base_r / (top.y - base_y)
    A = dx*dx + dz*dz - k*k * dy*dy
    B = 2 * ((ox-top.x)*dx + (oz-top.z)*dz - k*k*(oy-top.y)*dy)
    C = (ox-top.x)**2 + (oz-top.z)**2 - k*k*(oy-top.y)**2
    disc = B*B - 4*A*C
    if disc >= 0:
        sqrt_d = ti.sqrt(disc)
        t1 = (-B - sqrt_d) / (2 * A)
        t2 = (-B + sqrt_d) / (2 * A)
        # 分开判断，不用list循环
        if t1 > 1e-4:
            hit_y = oy + dy * t1
            if base_y <= hit_y <= top.y and t1 < t_min:
                t_min = t1
        if t2 > 1e-4:
            hit_y = oy + dy * t2
            if base_y <= hit_y <= top.y and t2 < t_min:
                t_min = t2
    # 底面圆盘
    if ti.abs(dy) > 1e-6:
        t_plane = (base_y - oy) / dy
        if t_plane > 1e-4:
            hit_x = ox + dx * t_plane
            hit_z = oz + dz * t_plane
            dist2 = (hit_x - top.x)**2 + (hit_z - top.z)**2
            if dist2 <= base_r**2 and t_plane < t_min:
                t_min = t_plane
    return t_min

@ti.func
def get_sphere_normal(hit_pos: vec3, center: vec3) -> vec3:
    return (hit_pos - center).normalized()

# 修复分支内return限制：先赋值变量，末尾统一返回
@ti.func
def get_cone_normal(hit_pos: vec3, top: vec3, base_y: ti.f32, base_r: ti.f32) -> vec3:
    k = base_r / (top.y - base_y)
    dx = hit_pos.x - top.x
    dz = hit_pos.z - top.z
    hit_y = hit_pos.y
    normal = ti.Vector([0.0, 0.0, 0.0])
    if ti.abs(hit_y - base_y) < 1e-3:
        normal = ti.Vector([0, -1, 0])
    else:
        normal = ti.Vector([dx, -k*k*(hit_y-top.y), dz])
    return normal.normalized()

@ti.func
def phong_shade(hit_pos: vec3, normal: vec3, obj_color: vec3,
                ka: ti.f32, kd: ti.f32, ks: ti.f32, shininess: ti.f32) -> vec3:
    L = (LIGHT_POS - hit_pos).normalized()
    V = (CAM_POS - hit_pos).normalized()
    N = normal.normalized()
    R = (2 * N.dot(L) * N - L).normalized()

    I_amb = ka * LIGHT_COLOR * obj_color

    dot_nl = ti.max(0.0, N.dot(L))
    I_diff = kd * dot_nl * LIGHT_COLOR * obj_color

    dot_rv = ti.max(0.0, R.dot(V))
    I_spec = ks * (dot_rv ** shininess) * LIGHT_COLOR

    final = I_amb + I_diff + I_spec
    return ti.math.clamp(final, 0.0, 1.0)

@ti.kernel
def render_frame(pixels: ti.template(), ka: ti.f32, kd: ti.f32, ks: ti.f32, shininess: ti.f32):
    INF = ti.f32(1e10)
    for y, x in pixels:
        u = (x / WIDTH - 0.5) * 2.0
        v = (y / HEIGHT - 0.5) * 2.0
        ray_dir = ti.Vector([u, v, -1.0]).normalized()
        ray = Ray(origin=CAM_POS, dir=ray_dir)

        t_sphere = ray_intersect_sphere(ray, SPHERE_CENTER, SPHERE_RADIUS)
        t_cone = ray_intersect_cone(ray, CONE_TOP, CONE_BASE_Y, CONE_BASE_RADIUS)

        t_near = ti.min(t_sphere, t_cone)
        # 提前初始化color，消除未定义报错
        color = BG_COLOR
        if t_near != INF:
            hit_pos = ray.origin + ray.dir * t_near
            if t_near == t_sphere:
                n = get_sphere_normal(hit_pos, SPHERE_CENTER)
                color = phong_shade(hit_pos, n, SPHERE_COLOR, ka, kd, ks, shininess)
            else:
                n = get_cone_normal(hit_pos, CONE_TOP, CONE_BASE_Y, CONE_BASE_RADIUS)
                color = phong_shade(hit_pos, n, CONE_COLOR, ka, kd, ks, shininess)
        pixels[y, x] = color