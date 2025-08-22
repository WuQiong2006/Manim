from manim import *
class daanjiexi1(Scene):
    def construct(self):
        t1= Text("解：").to_corner(UL)
        yt= MathTex(r"x^2+xy+y^2=3").shift(UP*2)
        t2= Text("令")
        t3= MathTex(r"\left\{\begin{matrix}x=u+v \\y=u-v\end{matrix}\right.").next_to(t2,RIGHT)
        t4= MathTex(r"u^2+\frac{v^2}{3}=1")
        g1=VGroup(t2,t3).move_to(ORIGIN)
        g2=VGroup(yt,t3) 
        self.play(Write(t1))
        self.play(FadeIn(yt))
        self.play(Write(g1))
        self.wait(2)
        self.play(FadeOut(t2),Transform(g2, t4))
        self.wait(2)

        ellipse = Ellipse(
            width=4,  # 水平直径
            height=3, # 垂直直径
            color=GREEN,
            fill_opacity=0.5
        )
        self.play(Create(ellipse), run_time=2)
        self.wait(1)
