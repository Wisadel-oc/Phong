计算机图形学实验：光线投射 RayCasting + Phong 局部光照模型
基于 Taichi 1.7.4 实现隐式几何体光线追踪渲染，包含球体、圆锥求交、Z 缓冲深度遮挡、完整 Phong 光照三分量、实时 UI 交互滑块，完全匹配课程实验要求。

项目目录结构
Phong/
├── assets/
│   └── demo.gif          # 程序运行演示动图
├── src/
│   ├── config.py         # 全局常量、场景、材质参数配置
│   ├── renderer.py       # 光线求交、法向量计算、Phong着色内核
│   └── main.py           # 主窗口、UI交互、渲染循环入口
├── .gitignore            # Git忽略缓存、环境、编译临时文件
├── pyproject.toml        # uv 项目依赖配置
├── uv.lock               # uv 依赖锁定文件
└── README.md             # 项目说明文档

运行演示
![程序运行GIF](./assets/demo.gif)

环境依赖
依赖包
Python 3.13
Taichi 1.7.4
numpy

运行方式
终端进入项目 Phong/src 目录；
执行启动命令：
python main.py
弹出图形窗口，左侧面板拖动滑块调节光照参数，关闭窗口退出程序。