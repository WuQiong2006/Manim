from manim import *
import numpy as np
class S2P2(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            x_length=10,
            y_length=6,
            axis_config={"include_numbers": False}
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")

        t1= MathTex(r"x=0").to_edge(UP).shift(DR)
        t2= MathTex(r"y=0").to_edge(RIGHT).shift(UL)
        g1=VGroup(t1,t2)

        l1=axes.plot(lambda x:-x+3,color=BLUE)
        l2=axes.plot(lambda x:x-1,color=RED)

        eq1=MathTex(r"y=-x+2u").move_to(l1).shift(LEFT*2).match_color(l1)
        eq2=MathTex(r"y=x-2v").move_to(l2).shift(RIGHT*2).match_color(l2)
        eq3=MathTex(r"y=-x").shift(LEFT*3+UP).match_color(l1)
        eq4=MathTex(r"y=x").shift(RIGHT*3+UP).match_color(l2)

        u=MathTex(r"v=\frac{x-y}{2}=0",color=RED).to_edge(UP).shift(DR)
        ut=Text("u轴：").match_color(u)
        gu=VGroup(ut,u).scale(0.8).arrange(RIGHT, buff=0.5).shift(LEFT*4+DOWN*1)
        bgu=VGroup(gu, eq2)
        v=MathTex(r"u=\frac{x+y}{2}=0",color=BLUE).to_edge(LEFT).shift(UR)
        vt=Text("v轴：").match_color(v)
        gv=VGroup(vt,v).scale(0.8).arrange(RIGHT, buff=0.5).next_to(gu,DOWN, buff=0.5)
        bgv=VGroup(gv, eq1)

        self.play(Create(axes), Write(axes_labels))
        self.wait(1)
        self.play(TransformFromCopy(axes_labels,g1))
        self.wait(1)
        self.play(FadeOut(g1))
        self.play(Create(l1), Create(l2),Write(eq1), Write(eq2),run_time=1.5)
        self.play(Write(gu))
        self.play(Write(gv))
        self.wait(2)
        self.play(l2.animate.move_to(ORIGIN),ReplacementTransform(bgu,eq4),run_time=2)
        self.wait(2)
        self.play(l1.animate.move_to(ORIGIN),ReplacementTransform(bgv,eq3),run_time=2)
        self.wait(2)
        self.play(FadeOut(VGroup(eq3,eq4)))
        self.wait(2)

        u0=MathTex(r"u=\frac{x+y}{2}>0",color=BLUE).move_to([3,1,0])
        v0=MathTex(r"v=\frac{x-y}{2}>0",color=RED).move_to([3,-1,0])
        ueq1=MathTex(r"y>-x",color=BLUE).move_to(u0)
        ueq2=MathTex(r"y<x",color=RED).move_to(v0)

        self.play(Write(u0))
        self.wait(1)
        self.play(ReplacementTransform(u0,ueq1),run_time=1)
        self.wait(1)
        self.play(Write(v0))
        self.wait(1)
        self.play(ReplacementTransform(v0,ueq2),run_time=1)
        self.wait(2)
        self.play(FadeOut(VGroup(ueq1,ueq2)))
        self.wait(2)

        axes2 = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=6* np.sqrt(2),
            y_length=6* np.sqrt(2),
            axis_config={"include_numbers": False},
            x_axis_config={'color': BLUE},
            y_axis_config={'color': RED},
        )
        axes_labels2 = axes2.get_axis_labels(x_label=MathTex("v",color=BLUE), y_label=MathTex("u", color=RED))
        axes2.rotate(-PI/4)
        axes_labels2.rotate(-PI/4, about_point=ORIGIN)
        self.play(ReplacementTransform(VGroup(l1,l2),axes2), Write(axes_labels2))
        self.wait(2)

        e= Ellipse(
            width=2*np.sqrt(6),  # 水平直径
            height=2*np.sqrt(2), # 垂直直径
            color=GREEN,
            fill_opacity=0.5
        ).rotate(-PI/4)

        self.play(Create(e))
        self.wait(2)

        



class S2P2_1(Scene):
    def construct(self):
        l1 = Line(ORIGIN, [1,1,0], color=YELLOW)
        l2 = Line(ORIGIN, [1,0,0], color=YELLOW)
        l3 = Line([1,0,0], [1,1,0], color=YELLOW)
        t= MathTex(r"1").move_to(l1).shift(UL*0.2).match_color(l1).scale(0.9)
        t1 = MathTex(r"\sqrt{2}").move_to(l1).shift(UL*0.4).match_color(l1).scale(0.8)
        t2 = MathTex(r"1").move_to(l2).shift(DOWN*0.3).match_color(l2).scale(0.8)
        t3 = MathTex(r"1").move_to(l3).shift(RIGHT*0.3).match_color(l3).scale(0.8)
        self.play(Create(l1))
        self.play(Write(t))
        self.wait(1)
        self.play(Create(l2),Write(t2))
        self.play(Create(l3),Write(t3))
        self.play(Transform(t, t1))
        self.wait(2)
        
        