from manim import *
import numpy as np
class S3P4_1(Scene):
    def construct(self):
        xyaxes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3.5, 3.5, 1],
            x_length=10,
            y_length=7,
            axis_config={"include_numbers": False}
        )
        xyaxes_labels = xyaxes.get_axis_labels(x_label="x", y_label="y")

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

        

        la=Line(uvaxes.c2p(-2,0), uvaxes.c2p(0,2), color=GREEN)
        lb=Line(uvaxes.c2p(0,0), uvaxes.c2p(0,2), color=GREEN)
        lc=Line(uvaxes.c2p(-2,0), uvaxes.c2p(0,0), color=GREEN)
        ta= MathTex(r"a=2\sqrt{2}", color=GREEN)
        tb= MathTex(r"b=2", color=GREEN)
        tc= MathTex(r"c=2", color=GREEN)
        gt=VGroup(ta, tb, tc).arrange(RIGHT, buff=1).to_corner(UR)
        eq= MathTex(r"\frac{v^{2}}{8}+\frac{u^{2}}{4}=1 ", color=GREEN).move_to(gt)

        

        m=Dot(color=YELLOW).move_to(uvaxes.c2p(2, np.sqrt(2)))
        mt= MathTex(r"M", color=YELLOW).next_to(m, RIGHT, buff=0.2).scale(0.7)
        mc= MathTex(r"(x,y)", color=YELLOW).next_to(mt, RIGHT, buff=0).scale(0.7)
        
        self.add(xyaxes, xyaxes_labels, uvaxes, uvaxes_labels,e,f1,f2,ft1,ft2,eq,)

        a=Dot(color=YELLOW).move_to(uvaxes.c2p(0, 2))
        at= MathTex(r"A").next_to(a, RIGHT, buff=0.2).scale(0.7)
        acxy1= MathTex(r"(")
        acxy2= MathTex(r"\sqrt{3}")
        acxy3= Text(" , ")
        acxy4= MathTex(r"1")
        acxy5= MathTex(r")")
        acxy = VGroup(acxy1, acxy2, acxy3, acxy4, acxy5).arrange(RIGHT, buff=0.1).next_to(a, RIGHT, buff=0.4).scale(0.7)
        acxy3.shift(DOWN*0.1)
        acuv1= MathTex(r"(")
        acuv2= MathTex(r"0",color=BLUE)
        acuv3= Text(" , ")
        acuv4= MathTex(r"2",color=RED)
        acuv5= MathTex(r")")
        acuv = VGroup(acuv1, acuv2, acuv3, acuv4, acuv5).arrange(RIGHT, buff=0.1).next_to(acxy, RIGHT, buff=0.1).scale(0.7)
        acuv3.shift(DOWN*0.1)

        self.play(Create(a), Write(at))
        self.wait(1)
        self.play(Write(acxy))
        self.wait(1)
        self.play(Write(acuv))
        self.wait(2)


        kuohao= MathTex(r"\left\{\begin{matrix} \\  \end{matrix}\right.").move_to([3, -1, 0]).stretch(1.5, dim=1)
        x= MathTex(r"x").next_to(kuohao, RIGHT, buff=0.2).shift(UP*0.25)
        y= MathTex(r"y").next_to(kuohao, RIGHT, buff=0.2).shift(DOWN*0.25)
        dengyuhao1= MathTex(r"=").next_to(x, RIGHT, buff=0.2)
        dengyuhao2= MathTex(r"=").next_to(y, RIGHT, buff=0.2)
        xeq= MathTex(r"mu+nv",substrings_to_isolate=['u','v']).next_to(dengyuhao1, RIGHT, buff=0.2)
        yeq= MathTex(r"nu-mv",substrings_to_isolate=['u','v']).next_to(dengyuhao2, RIGHT, buff=0.2)
        xeq.set_color_by_tex("u", RED)
        xeq.set_color_by_tex("v", BLUE)
        yeq.set_color_by_tex("u", RED)
        yeq.set_color_by_tex("v", BLUE)
        g1=VGroup(kuohao, x, y, dengyuhao1, dengyuhao2, xeq, yeq)
        self.play(Write(VGroup(kuohao, x, y, dengyuhao1, dengyuhao2)))
        self.wait(1)
        self.play(Write(xeq))
        self.wait(1)
        self.play(Write(yeq))
        self.wait(2)

        kuohao2= MathTex(r"\left\{\begin{matrix} \\  \end{matrix}\right.").move_to([2.5, -2.5, 0]).scale(1.5)
        x2= MathTex(r"\sqrt{3}").next_to(kuohao2, RIGHT, buff=0.2).shift(UP*0.25)
        y2= MathTex(r"1").next_to(kuohao2, RIGHT, buff=0.2).shift(DOWN*0.25)
        dengyuhao12= MathTex(r"=").next_to(x2, RIGHT, buff=0.2)
        dengyuhao22= MathTex(r"=").next_to(y2, RIGHT, buff=0.2)
        xeq2= MathTex(r"m\cdot2+n\cdot0",substrings_to_isolate=['2','0']).next_to(dengyuhao12, RIGHT, buff=0.2)
        yeq2= MathTex(r"n\cdot2-m\cdot0",substrings_to_isolate=['2','0']).next_to(dengyuhao22, RIGHT, buff=0.2)
        xeq2.set_color_by_tex("2", RED)
        xeq2.set_color_by_tex("0", BLUE)
        yeq2.set_color_by_tex("2", RED)
        yeq2.set_color_by_tex("0", BLUE)
        g2=VGroup(kuohao2, x2, y2, dengyuhao12, dengyuhao22, xeq2, yeq2)

        self.play(TransformFromCopy(g1, g2))
        self.wait(1)

        mneq= MathTex(r"\left\{\begin{matrix}m=\frac{\sqrt[]{3} }{2}  \\n=\frac{1}{2} \end{matrix}\right.").move_to(g2)
        self.play(ReplacementTransform(g2, mneq))
        self.wait(2)

        kuohao3=kuohao.copy().move_to([3, -2, 0]).stretch(1.5, dim=1).scale(2)
        x3=x.copy().next_to(kuohao3, RIGHT, buff=0.2).shift(UP*0.75)
        y3=y.copy().next_to(kuohao3, RIGHT, buff=0.2).shift(DOWN*0.75)
        dengyuhao13= dengyuhao1.copy().next_to(x3, RIGHT, buff=0.2)
        dengyuhao23= dengyuhao2.copy().next_to(y3, RIGHT, buff=0.2)
        xeq3= MathTex(r"\frac{\sqrt{3}}{2}u+\frac{1}{2}v",substrings_to_isolate=['u','v']).set_color_by_tex("u", RED).set_color_by_tex("v", BLUE).next_to(dengyuhao13, RIGHT, buff=0.2)
        yeq3= MathTex(r"\frac{1}{2}u-\frac{\sqrt{3}}{2}v",substrings_to_isolate=['u','v']).set_color_by_tex("u", RED).set_color_by_tex("v", BLUE).next_to(dengyuhao23, RIGHT, buff=0.2)
        g3=VGroup(kuohao3, x3, y3, dengyuhao13, dengyuhao23, xeq3, yeq3)
        self.play(FadeTransformPieces(g1, g3),FadeOut(mneq))
        self.wait(2)
        
        self.play(Flash(a, color=YELLOW, flash_radius=0.3, run_time=1))
        self.wait(1)
        e2=Ellipse(
            width=4,
            height=4* np.sqrt(2),
            color=YELLOW,
            fill_color=YELLOW,
            fill_opacity=0
        ).rotate(PI/6, about_point=ORIGIN)
        self.play(Create(e2))
        self.play(FadeOut(e2))
        self.wait(2)

        self.play(FadeOut(VGroup(a, at, acxy, acuv)))
        self.play(VGroup(xyaxes, xyaxes_labels,uvaxes,uvaxes_labels,e,f1,f2,ft1,ft2).animate.to_edge(LEFT).scale(0.8),
                  g3.animate.set_x(eq.get_x()).scale(0.8))
        t6= MathTex(r"7x^{2} +2\sqrt{3} xy+5y^{2} =32", color=WHITE)
        t6.move_to(eq).set_y(1).scale(0.8)
        self.play(FadeIn(t6))
        self.wait(2)

        sec.scale(0.8).move_to(xyaxes.c2p(0, 0),aligned_edge=DL)
        degree.scale(0.8).move_to(xyaxes.c2p(0.4, 0.4 * np.sqrt(3)))
        
        self.play(Create(sec))
        self.play(Write(degree))
        box=SurroundingRectangle(g3, color=YELLOW, buff=0.2)
        self.play(Create(box))
        self.play(FadeOut(box,eq,t6))
        self.wait(2)

        sin=MathTex(r"\sin")
        d60_1 = MathTex(r"60^{\circ}",color=YELLOW)
        d60_2 = MathTex(r"60^{\circ}",color=YELLOW)
        cos=MathTex(r"\cos")
        sin60=VGroup(sin,d60_1).arrange(RIGHT,buff=0.2).move_to(g3.get_center() + UP * 2).scale(0.7)
        cos60=VGroup(cos,d60_2).arrange(RIGHT,buff=0.2).move_to(g3.get_center() + UP* 2+RIGHT*1.5).scale(0.7)
        self.play(Write(sin60),Write(cos60))
        self.wait(1)
        self.play(Flash(degree, color=YELLOW, flash_radius=0.2))
        self.wait(2)

        self.play(FadeOut(xyaxes,xyaxes_labels,uvaxes,uvaxes_labels,f1,f2,ft1,ft2,e,sin60,cos60,sec,degree))
        
        kuohao4=kuohao.copy().stretch(1.5, dim=1).scale(2)
        x4=x.copy().next_to(kuohao4, RIGHT, buff=0.2).shift(UP*0.75)
        y4=y.copy().next_to(kuohao4, RIGHT, buff=0.2).shift(DOWN*0.75)
        dengyuhao14= dengyuhao1.copy().next_to(x4, RIGHT, buff=0.2)
        dengyuhao24= dengyuhao2.copy().next_to(y4, RIGHT, buff=0.2)
        xeq4= MathTex(r"\sin\theta\cdotu+\cos\theta\cdotv",substrings_to_isolate=['u','v']).set_color_by_tex("u", RED).set_color_by_tex("v", BLUE).next_to(dengyuhao14, RIGHT, buff=0.2)
        yeq4= MathTex(r"\cos\theta\cdotu-\sin\theta\cdotv",substrings_to_isolate=['u','v']).set_color_by_tex("u", RED).set_color_by_tex("v", BLUE).next_to(dengyuhao24, RIGHT, buff=0.2)
        g4=VGroup(kuohao4, x4, y4, dengyuhao14, dengyuhao24, xeq4, yeq4).move_to(ORIGIN)
        self.play(FadeTransformPieces(g3,g4))
        self.wait(2)

