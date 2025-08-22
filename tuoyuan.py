from manim import *
import numpy as np
class ShowAxesThenEllipse(Scene):
    def construct(self):
        # 创建坐标轴
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            x_length=8,
            y_length=6,
            axis_config={"color": BLUE},
        )
        
        # 添加坐标轴标签
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # 动画1：显示坐标轴
        self.play(Create(axes), Write(axes_labels))
        self.wait(0.5)
        
        # 创建椭圆（水平方向半轴长2，垂直方向半轴长1.5）
        ellipse = Ellipse(
            width=4,  # 水平直径
            height=3, # 垂直直径
            color=GREEN,
            fill_opacity=0.5
        )
        
        # 动画2：绘制椭圆
        self.play(Create(ellipse), run_time=2)
        self.wait(1)
        
        # 添加标题
        title = Text("椭圆在坐标轴中的表示", font_size=24).to_corner(UL)
        self.play(Write(title))
        self.wait(2)