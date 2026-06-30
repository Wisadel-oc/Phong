import taichi as ti

WIDTH = 800
HEIGHT = 800

CAM_POS = ti.Vector([0.0, 0.0, 5.0])
LIGHT_POS = ti.Vector([2.0, 3.0, 4.0])
LIGHT_COLOR = ti.Vector([1.0, 1.0, 1.0])
BG_COLOR = ti.Vector([0.0, 0.2, 0.2])

# 球体
SPHERE_CENTER = ti.Vector([-1.2, -0.2, 0.0])
SPHERE_RADIUS = 1.2
SPHERE_COLOR = ti.Vector([0.8, 0.1, 0.1])

# 圆锥
CONE_TOP = ti.Vector([1.2, 1.2, 0.0])
CONE_BASE_Y = -1.4
CONE_BASE_RADIUS = 1.2
CONE_COLOR = ti.Vector([0.6, 0.2, 0.8])

DEFAULT_KA = 0.2
DEFAULT_KD = 0.7
DEFAULT_KS = 0.5
DEFAULT_SHININESS = 32.0