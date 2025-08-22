from manim import *
import numpy as np
class S2P1_2(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            x_length=10,
            y_length=6,
            axis_config={"include_numbers": False}
        )
        axes_labels = axes.get_axis_labels(x_label="v", y_label="u")

        e = Ellipse(
            width=2*np.sqrt(3),  # 水平直径
            height=2, # 垂直直径
            color=GREEN,
            fill_opacity=0.5
        )

        t= MathTex(r"\frac{v^2}{3}+u^2=1")

        g=VGroup(axes, axes_labels, e)

        self.play(FadeIn(t,e))
        self.wait(1)
        self.play(t.animate.shift(UL*2).match_color(e),Create(axes), Write(axes_labels),run_time=2)
        self.wait(2)
        self.play(g.animate.rotate(-PI/4),t.animate.move_to(UP*3),run_time=2)