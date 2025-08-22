from manim import *
class jiantoutuoyuan(Scene):
    def construct(self):
        ellipse = Ellipse(
            width=4,  # 水平直径
            height=3, # 垂直直径
            color=GREEN,
            fill_opacity=0.5
        ).to_edge(RIGHT)

        #绘制箭头
        arrow = Arrow(start=ellipse.get_left()+LEFT*7, 
                      end=ellipse.get_left(), 
                      color=YELLOW,
                      buff=1,
                      stroke_width=2)
        self.play(Create(arrow), run_time=2)
         
        # 动画2：绘制椭圆
        self.play(Create(ellipse), run_time=2)
        self.wait(1)
        self.play(ellipse.animate.rotate(-PI/4), run_time=2)

        