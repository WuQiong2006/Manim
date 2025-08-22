from manim import *
import numpy as np
class S6(Scene):
    def construct(self):
        xyaxes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3.5, 3.5, 1],
            x_length=10,
            y_length=7,
            axis_config={"include_numbers": False}
        )
        xyaxes_labels = xyaxes.get_axis_labels(x_label="x", y_label="y")
        self.play(Create(xyaxes), Write(xyaxes_labels))
        self.wait(1)

        f1_1 = xyaxes.plot(lambda x: 1/x, x_range=[-5, -0.2])
        f1_2 = xyaxes.plot(lambda x: 1/x, x_range=[0.2, 5])
        f1 = VGroup(f1_1, f1_2)

        f2_1 = xyaxes.plot(lambda x: x+1/x, x_range=[-5, -0.2])
        f2_2 = xyaxes.plot(lambda x: x+1/x, x_range=[0.2, 5])
        f2 = VGroup(f2_1, f2_2)

        f3_1 = xyaxes.plot(lambda x: x-1/x, x_range=[-5, -0.2])
        f3_2 = xyaxes.plot(lambda x: x-1/x, x_range=[0.2, 5])
        f3 = VGroup(f3_1, f3_2)
        e1=MathTex(r'y=\frac{1}{x}')
        e2=MathTex(r'y=x+\frac{1}{x}')
        e3=MathTex(r'y=x-\frac{1}{x}')
        g=VGroup(e1,e2,e3).move_to([3,1,0])

        self.play(Create(f1),Write(e1))
        self.wait()
        self.play(FadeTransformPieces(f1,f2),FadeTransformPieces(e1,e2))
        self.wait()
        self.play(FadeTransformPieces(f2,f3),FadeTransformPieces(e2,e3))
        self.wait(2)
