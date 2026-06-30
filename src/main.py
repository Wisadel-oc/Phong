import taichi as ti
from config import *
from renderer import render_frame

ti.init(arch=ti.cpu)
pixels = ti.Vector.field(3, ti.f32, shape=(HEIGHT, WIDTH))

window = ti.ui.Window("Phong光照光线投射实验 | 球体+圆锥", res=(WIDTH, HEIGHT))
canvas = window.get_canvas()
gui = window.get_gui()

ka = DEFAULT_KA
kd = DEFAULT_KD
ks = DEFAULT_KS
shininess = DEFAULT_SHININESS

while window.running:
    # 平铺UI，不使用子窗口，彻底规避sub_window参数报错
    gui.text("==== Phong 参数调节 ====")
    ka = gui.slider_float("Ka 环境光", ka, 0.0, 1.0)
    kd = gui.slider_float("Kd 漫反射", kd, 0.0, 1.0)
    ks = gui.slider_float("Ks 高光系数", ks, 0.0, 1.0)
    shininess = gui.slider_float("Shininess 高光指数", shininess, 1.0, 128.0)

    render_frame(pixels, ka, kd, ks, shininess)
    canvas.set_image(pixels)
    window.show()