from manim import *
import numpy as np
class demo3(Scene):
    def construct(self):
        t=Text("傅里叶变换", font_size=36).to_edge(UP)
        self.play(Write(t))
        axes= Axes(
            x_range=[-2*PI, 2*PI],
            y_range=[-2, 2],
            axis_config={"color": BLUE},
        )
        graph=axes.plot(lambda x: np.sin(x)+np.cos(2*x), color=RED)
        s1=axes.plot(lambda x: np.sin(x), color=YELLOW)
        s2=axes.plot(lambda x: np.cos(2*x), color=GREEN)
        group=VGroup(s1,s2)
        self.play(Create(axes),run_time=1)
        self.play(Create(graph), run_time=2)
        self.play(Transform(graph, group), run_time=2)
        self.wait(2)