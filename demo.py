from manim import *

class dot(Scene):
    def construct(self):
        dot= Dot(color=YELLOW).move_to([1,1,0])
        self.play(Create(dot))
        self.play(Flash(dot, color=YELLOW, flash_radius=0.5, run_time=1))
        self.wait(1)

class arc(Scene):
    def construct(self):
        redarc = Arc(radius=3, angle=PI/3, color=RED).add_tip()
        bluearc= Arc(radius=3, angle=PI/3, color=BLUE).add_tip().to_edge(DOWN)
        self.play(Create(VGroup(redarc, bluearc)))
        self.wait(1)

class jiaodubiangongshi(Scene):
    def construct(self):
        t1=MathTex(r'\theta?',).shift(LEFT*1.5).scale(1.5)
        t2= MathTex(r"\left\{\begin{matrix}x=? \\y=?\end{matrix}\right.").shift(RIGHT*1.5).scale(1.5)
        self.play(Write(t1))
        self.wait(1)
        self.play(TransformFromCopy(t1, t2))
        self.wait(1)

class teshudaoyiban(Scene):
    def construct(self):
        t1=Text("特殊", font_size=60).set_color(RED).shift(LEFT*1.2)
        t2=Text("一般", font_size=60).set_color(BLUE).shift(RIGHT*1.2)
        self.play(Write(t1))
        self.wait(1)
        self.play(TransformFromCopy(t1,t2))
        self.wait(1)

from manim import *

class ColorMathTex(Scene):
    def construct(self):
        x3=MathTex(r'x=a\cos\alpha\cos\theta+a\sin\alpha\sin\theta',substrings_to_isolate=[r'a\cos\alpha',r'a\sin\alpha'])
        x3_colored = x3.copy()
        x3_colored.set_color_by_tex(r'a\cos\alpha', BLUE)
        x3_colored.set_color_by_tex(r'a\sin\alpha', RED)

        self.add(x3_colored)


class S5(Scene):
    def construct(self):
        x6=MathTex(r'x=c_{1} (\cos\theta\cdot v-\sin\theta\cdot u)',substrings_to_isolate=['u','v',r'c_{1} ']).set_color_by_tex('v', BLUE).set_color_by_tex('u', RED).set_color_by_tex(r'c_{1} ', YELLOW)
        y6=MathTex(r'y=c_{2} (\sin\theta\cdot v+\cos\theta\cdot u)',substrings_to_isolate=['u','v',r'c_{2} ']).set_color_by_tex('v', BLUE).set_color_by_tex('u', RED).set_color_by_tex(r'c_{2} ', YELLOW)
        gxy=VGroup(x6,y6).arrange(DOWN)
        self.add(gxy)

class S5_1(Scene):
    def construct(self):
        kuohao= MathTex(r"\left\{\begin{matrix} \\  \end{matrix}\right.").move_to([3, -1, 0]).stretch(1.5, dim=1).scale(2)
        x= MathTex(r"x").next_to(kuohao, RIGHT, buff=0.2).shift(UP*0.75)
        y= MathTex(r"y").next_to(kuohao, RIGHT, buff=0.2).shift(DOWN*0.75)
        dengyuhao1= MathTex(r"=").next_to(x, RIGHT, buff=0.2)
        dengyuhao2= MathTex(r"=").next_to(y, RIGHT, buff=0.2)
        xeq= MathTex(r"\frac{\sqrt{2}}{2}u+\frac{\sqrt{2}}{2}v").next_to(dengyuhao1, RIGHT, buff=0.2)
        yeq= MathTex(r"\frac{\sqrt{2}}{2}u-\frac{\sqrt{2}}{2}v").next_to(dengyuhao2, RIGHT, buff=0.2)
        g1=VGroup(kuohao, x, y, dengyuhao1, dengyuhao2, xeq, yeq)

        self.add(g1)

class weisheng(Scene):
    def construct(self):
        t11=Text('敢于')
        t12=Text('质疑').set_color(RED)
        t1= VGroup(t11, t12).arrange(RIGHT, buff=0.1)
        t21=Text('善于')
        t22=Text('联想').set_color(YELLOW)
        t2= VGroup(t21, t22).arrange(RIGHT, buff=0.1)
        t31=Text('大胆')
        t32=Text('假设').set_color(BLUE)
        t3= VGroup(t31, t32).arrange(RIGHT, buff=0.1)
        t41=Text('小心')
        t42=Text('求证').set_color(GREEN)
        t4= VGroup(t41, t42).arrange(RIGHT, buff=0.1)
        t= VGroup(t1, t2, t3, t4).arrange(RIGHT, buff=0.7)

        for i in t:
            self.play(FadeIn(i))
            self.wait(1)

