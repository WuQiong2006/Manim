from manim import *
import numpy as np
class S4(Scene):
    def construct(self):
        t1=MathTex(r"7 \sin ^{2} \theta \cdot u^{2}+14 \sin \theta \cos \theta \cdot u v+7 \cos ^{2} \theta\cdot v^{2}+2 \sqrt{3} \sin \theta \cos \theta\cdot u^{2}-2 \sqrt{3} \sin \theta \cos \theta\cdot v^{2}+2 \sqrt{3}\left(\cos ^{2} \theta-\sin ^{2} \theta\right)\cdot u v +5 \cos ^{2} \theta\cdot u^{2}-10 \sin \theta \cos \theta\cdot u v+5 \sin ^{2} \theta\cdot v^{2}=32",substrings_to_isolate=['u','v']).set_color_by_tex("u", RED).set_color_by_tex("v", BLUE)
        t1.scale(0.39)
        t21=MathTex(r'\left(7 \sin ^{2} \theta+2 \sqrt{3} \sin \theta \cos\theta +5 \cos ^{2} \theta\right) u^{2}+\left(7 \cos ^{2} \theta-2 \sqrt{3} \sin \theta \cos \theta+5 \sin ^{2} \theta\right) v^{2}+  ',substrings_to_isolate=['u','v']).set_color_by_tex("u", RED).set_color_by_tex("v", BLUE)
        t22=MathTex(r'\left[4 \sin \theta \cos \theta+2 \sqrt{3}\left(\cos ^{2} \theta-\sin ^{2} \theta\right)\right]')
        t23=MathTex(r' uv=32',substrings_to_isolate=['u','v']).set_color_by_tex("u", RED).set_color_by_tex("v", BLUE)
        t2=VGroup(t21,t22,t23).arrange(RIGHT,buff=0.2)
        t2.move_to(ORIGIN).scale(0.5)
        self.play(Write(t1),run_time=2)
        self.wait(2)
        self.play(Transform(t1,t2))
        self.wait(2)
        e1=MathTex(r'4 \sin \theta \cos \theta+2 \sqrt{3}\left(\cos ^{2} \theta-\sin ^{2} \theta\right)=0')
        e2=MathTex(r'2\sin2\theta+2\sqrt{3}\cos2\theta=0')
        e3=MathTex(r'\tan2\theta=-\sqrt{3}')
        e4=MathTex(r'\theta=60^{\circ}')
        g=VGroup(e1,e2,e3,e4).arrange(DOWN,buff=0.5).move_to(ORIGIN)
        
        self.play(FadeOut(t1,t21,t23),Transform(t22,e1))
        self.wait(1)
        e0=e1
        for e in [e2, e3, e4]:
            self.play(TransformFromCopy(e0, e))
            e0 = e
        self.wait(2)

class S4_1(Scene):
    def construct(self):
        t=Text('待定系数法',color=YELLOW)
        a=Arc(radius=3, start_angle=-2*PI/3,angle=PI/3, color=YELLOW).add_tip().shift(UP*4+RIGHT*2)
        self.play(Write(t))
        self.wait()
        self.play(Transform(t,a))
        self.wait(2)
