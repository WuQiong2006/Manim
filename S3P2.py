from manim import *
import numpy as np
class S3P2(Scene):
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

        uvaxes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=8,
            y_length=8,
            axis_config={"include_numbers": False},
            x_axis_config={'color': BLUE},
            y_axis_config={'color': RED},
        )
        uvaxes_labels = uvaxes.get_axis_labels(x_label=MathTex("v", color=BLUE), y_label=MathTex("u", color=RED))
        uvaxes.rotate(-PI/3)
        uvaxes_labels.rotate(-PI/3, about_point=ORIGIN)
        
        sec=Sector(
            start_angle=PI/6,
            angle=PI/3,
            radius=0.5,
            fill_color=YELLOW,
            fill_opacity=0.5,
            stroke_color=YELLOW,
            stroke_width=2
        )
        degree= MathTex(r"60^{\circ}", color=YELLOW).move_to([0.4,0.4* np.sqrt(3), 0]).scale(0.5)
        
        self.play(TransformFromCopy(VGroup(xyaxes,xyaxes_labels), VGroup(uvaxes,uvaxes_labels)),Create(sec))
        self.play(Write(degree))
        self.wait(1)
        self.play(FadeOut(sec), FadeOut(degree))
        self.wait(1)

        self.play(VGroup(uvaxes,uvaxes_labels).animate.scale(1.2))
        self.play(VGroup(uvaxes,uvaxes_labels).animate.scale(1/1.2))
        self.wait(2)

        e= Ellipse(
            width=4* np.sqrt(2),
            height=4,
            color=GREEN,
            fill_color=GREEN,
            fill_opacity=0
        ).rotate(-PI/3, about_point=ORIGIN)
        f1=Dot(color=GREEN).move_to(uvaxes.c2p(-2, 0))
        f2=Dot(color=GREEN).move_to(uvaxes.c2p(2, 0))
        ft1= MathTex("F1", color=GREEN).next_to(f1, DOWN*0.25+LEFT*0.25*np.sqrt(3)).scale(0.7)
        ft2= MathTex("F2", color=GREEN).next_to(f2, DOWN*0.25+LEFT*0.25*np.sqrt(3)).scale(0.7)
        fc1=MathTex(r"(-1,\sqrt{3})", color=GREEN).next_to(ft1,RIGHT,buff=0).scale(0.7)
        fc2=MathTex(r"(1,-\sqrt{3})", color=GREEN).next_to(ft2,RIGHT,buff=0).scale(0.7)

        self.play(Create(e), Create(f1), Create(f2), Write(ft1), Write(ft2))
        self.wait(2)

        la=Line(uvaxes.c2p(-2,0), uvaxes.c2p(0,2), color=GREEN)
        lb=Line(uvaxes.c2p(0,0), uvaxes.c2p(0,2), color=GREEN)
        lc=Line(uvaxes.c2p(-2,0), uvaxes.c2p(0,0), color=GREEN)
        ta= MathTex(r"a=2\sqrt{2}", color=GREEN)
        tb= MathTex(r"b=2", color=GREEN)
        tc= MathTex(r"c=2", color=GREEN)
        gt=VGroup(ta, tb, tc).arrange(RIGHT, buff=1).to_corner(UR)
        eq= MathTex(r"\frac{v^{2}}{8}+\frac{u^{2}}{4}=1 ", color=GREEN).move_to(gt)

        self.play(Create(la))
        self.play(ReplacementTransform(la,ta))
        self.play(Create(lb))
        self.play(ReplacementTransform(lb,tb))
        self.play(Create(lc))
        self.play(ReplacementTransform(lc,tc))
        self.wait(1)
        self.play(ReplacementTransform(gt, eq))
        self.wait(2)

        self.play(Write(fc1), Write(fc2))
        self.wait(2)

        m=Dot(color=YELLOW).move_to(uvaxes.c2p(2, np.sqrt(2)))
        mt= MathTex(r"M", color=YELLOW).next_to(m, RIGHT, buff=0.2).scale(0.7)
        mc= MathTex(r"(x,y)", color=YELLOW).next_to(mt, RIGHT, buff=0).scale(0.7)
        self.play(Create(m), Write(mt), Write(mc))
        self.wait(2)
        

class tuidaoguocheng(Scene):
    def construct(self):
        t1= MathTex(r"\sqrt{(x+1)^2+(y-\sqrt[]{3} )^2}+\sqrt{(x-1)^2+(y+\sqrt[]{3} )^2}=4\sqrt[]{2} ", color=WHITE)
        t2= MathTex(r"\sqrt{(x+1)^2+(y-\sqrt[]{3} )^2}=4\sqrt[]{2}-\sqrt{(x-1)^2+(y+\sqrt[]{3} )^2} ", color=WHITE)
        t3= MathTex(r"(x+1)^2+(y-\sqrt[]{3} )^2=32+8\sqrt{2}\sqrt{(x-1)^2+(y+\sqrt[]{3} )^2}+(x-1)^2+(y+\sqrt[]{3} )^2 ", color=WHITE)
        t4= MathTex(r"8-x+\sqrt{3}y=2\sqrt{2}\sqrt{(x-1)^2+(y+\sqrt[]{3} )^2}", color=WHITE)
        t5= MathTex(r"64-16x+16\sqrt{3}y+x^2-2x+1+y^2+2\sqrt{3}y+3=8\left[(x-1)^2+(y+\sqrt[]{3} )\right]^2", color=WHITE)
        t6= MathTex(r"7x^{2} +2\sqrt{3} xy+5y^{2} =32", color=WHITE)
        g= VGroup(t1, t2, t3, t4, t5, t6).arrange(DOWN, buff=0.5).scale(0.8)

        self.play(Write(t1))
        self.wait(1)
        #把上一个文本tranformfromcopy到下一个文本，依次循环
        t0=t1
        for t in [t2, t3, t4, t5, t6]:
            self.play(TransformFromCopy(t0, t))
            self.wait(1)
            t0 = t

        self.play(FadeOut(VGroup(t1, t2, t3, t4, t5)),t6.animate.move_to(ORIGIN).scale(1.2))

        box = SurroundingRectangle(t6, color=YELLOW, buff=0.1)
        self.play(Create(box))
        self.play(FadeOut(box))
        self.wait(2)
