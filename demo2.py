from manim import *
class demo2(Scene):
    def construct(self):
        s = Square(fill_opacity=0.5, color=RED)
        c1 = Circle(fill_opacity=0.5, color=RED).move_to(s.get_top())
        c2 = c1.copy().move_to(s.get_right())
        Group1=VGroup(s, c1, c2).rotate(PI/4)
        self.play(Create(s),Create(c1),Create(c2))
        self.wait()
        self.play(Group1.animate.to_edge(LEFT))
        self.wait()

        r1= Rectangle(height=4, width=4/5, fill_opacity=0.5, color=RED).rotate(PI/4)
        r2 = r1.copy().rotate(PI/2)
        Group2 = VGroup(r1, r2)
        self.play(Create(r1), Create(r2))
        self.wait()

        sbig= Square(fill_opacity=0.5, color=RED, side_length=(4+4/5)/2**0.5)
        cs1= Circle(fill_opacity=0.5, fill_color=BLACK, stroke_color=RED, radius=2/5).move_to(LEFT*0.7+ UP*0.5)
        cs2 = cs1.copy().move_to(RIGHT*0.7 + UP*0.5)
        Group3 = VGroup(sbig, cs1, cs2).to_edge(RIGHT)
        self.play(Create(Group3))
        self.wait()

        biggroup = VGroup(Group1, Group2, Group3)
        self.play(biggroup.animate.set_opacity(1))
        self.wait(3)
