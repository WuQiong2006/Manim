from manim import *
import numpy as np
class yuanti_1(Scene):
    def construct(self):
        #显示题干
        t1=Text("若x,y满足").shift(UP*2)
        t2=MathTex(r"x^2+xy+y^2=3").next_to(t1,RIGHT)
        t3=Text("，则（ ）").next_to(t2,RIGHT)
        g1=VGroup(t1,t2,t3).move_to(ORIGIN)
        self.play(Write(g1,run_time=1))
        self.wait(2)

        #题干移动，显示选项
        self.play(g1.animate.move_to(UP*2).scale(0.8))
        t4=MathTex(r"x+y\leqslant2",color=RED).shift(LEFT*2).rotate(PI/8)
        t5=MathTex(r"x^2+y^2\geqslant2",color=YELLOW).shift(RIGHT*2).rotate(-PI/10)
        t6=MathTex(r"5x-3y>4",color=BLUE).shift(DOWN*2)
        self.play(Write(t4),run_time=2/3)
        self.play(Write(t5),run_time=2/3)
        self.play(Write(t6),run_time=2/3) 
        self.wait(2)

        #文字部分移动到左边
        left_part = VGroup(g1, t4, t5, t6)
        self.play(left_part.animate.shift(LEFT*3.5).scale(0.8))

        # 添加分割线
        line1 = Line(ORIGIN,[0,6,0])
        line2=Line(ORIGIN,[0,-6,0])
        self.play(Create(line1),Create(line2))
        
        #文字变成图形
        
        # 创建右侧坐标系和椭圆
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-5, 5, 1],
            x_length=10,
            y_length=10,
            axis_config={"include_numbers": False}
        ).shift(RIGHT*3.5).scale(0.6)
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")

        self.play(Create(axes), Write(axes_labels))
        self.wait(1)

        axes2 = Axes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=8* np.sqrt(2),
            y_length=8* np.sqrt(2),
            axis_config={"include_numbers": False},
        ).shift(RIGHT*3.5).scale(0.6)
        axes_labels2 = axes2.get_axis_labels(x_label=MathTex("v"), y_label=MathTex("u"))
        axes2.rotate(-PI/4, about_point=axes2.get_center())
        axes_labels2.rotate(-PI/4, about_point=axes2.get_center())
        
        ellipse = Ellipse(
            width=1.2*np.sqrt(6),
            height=1.2*np.sqrt(2),
            color=GREEN,
            fill_opacity=0.5
        ).move_to(axes.get_center())

        self.play(Create(ellipse))
        self.wait(1)

        # 在xy坐标系中创建不等式对应的图形
        a=ValueTracker(2)
        b=ValueTracker(4)
        r=ValueTracker(np.sqrt(2))
        
        line1 = always_redraw(lambda:axes.plot(lambda x: a.get_value() - x, color=RED))
        line2 = always_redraw(lambda:axes.plot(lambda x: (5*x - b.get_value())/3, color=BLUE))
        circle = always_redraw(lambda:Circle(radius=0.6*r.get_value(), color=YELLOW).move_to(axes.get_center()))

        e1=always_redraw(lambda: MathTex(
            f"x+y =  {a.get_value():.1f}",font_size=36
        ).move_to(line1).shift(LEFT*2+DOWN).match_color(line1))
        
        e2=always_redraw(lambda: MathTex(
            f"5x-3y = {b.get_value():.1f}",font_size=36
        ).move_to(line2).shift(RIGHT*2).match_color(line2))
        
        e3=always_redraw(lambda: MathTex(
            f"x^{2}+y^{2} = {r.get_value():.1f}^{2}",font_size=36
        ).next_to(circle,UP).match_color(circle))

        l1=VGroup(line1,e1)
        l2=VGroup(line2,e2)
        c=VGroup(circle,e3)
        
        
        # 旋转所有图形
        self.play(
            TransformFromCopy(axes, axes2),
            TransformFromCopy(axes_labels, axes_labels2),
            ellipse.animate.rotate(-PI/4, about_point=axes2.get_center())
        )
        self.wait(2)
        # 将不等式文本变换为图形
        self.play(TransformFromCopy(t4, l1))
        self.wait(1)
        self.play(TransformFromCopy(t5, c))
        self.wait(1)
        self.play(TransformFromCopy(t6, l2))
        self.wait(1)

        self.play(
            a.animate.set_value(-3),
            b.animate.set_value(-15),
            r.animate.set_value(np.sqrt(6)),
            run_time=2
        )
        self.wait(2)

