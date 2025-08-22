from manim import *
class text(Scene):
    def construct(self):
        t=Text("坐标轴的旋转").set_color_by_gradient(RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE)
        self.play(Write(t))
        self.wait(2)