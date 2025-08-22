from manim import *
import numpy as np
class S2P1(Scene):
    def construct(self):
        t1=MathTex(r"\left\{\begin{matrix}x=u+v \\y=u-v\end{matrix}\right.")
        u= MathTex(r"u=\frac{x+y}{2}")
        v= MathTex(r"v=\frac{x-y}{2}")
        g1=VGroup(u,v).arrange(RIGHT, buff=1)
        y1= MathTex(r"y=-x+2u")
        y2= MathTex(r"y=x-2v")
        g2=VGroup(y1,y2).arrange(RIGHT, buff=1)
        self.play(Write(t1)) 
        self.wait(2)
        self.play(ReplacementTransform(t1, g1))
        self.wait(2)
        self.play(ReplacementTransform(g1, g2))
        self.wait(2)
        

        # Create axes
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            x_length=10,
            y_length=6,
            axis_config={"include_numbers": False}
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Initial parameters
        u_value = ValueTracker(1)
        v_value = ValueTracker(1)
        
        # Create lines
        line1 = always_redraw(lambda: axes.plot(
            lambda x: -x + 2*u_value.get_value(),
            color=BLUE
        ))
        line2 = always_redraw(lambda: axes.plot(
            lambda x: x - 2*v_value.get_value(),
            color=RED
        ))
        
        # Create dynamic equations
        equation1 = always_redraw(lambda: MathTex(
            f"y = -x + {2*u_value.get_value():.1f}"
        ).move_to(line1).shift(LEFT*2).match_color(line1))
        
        equation2 = always_redraw(lambda: MathTex(
            f"y = x - {2*v_value.get_value():.1f}"
        ).move_to(line2).shift(RIGHT*2).match_color(line2))
        
        # Add everything to scene
        self.play(Create(axes), Write(axes_labels))
        self.play(Create(line1), Create(line2), ReplacementTransform(y1,equation1), ReplacementTransform(y2,equation2))
        self.wait(1)
        
        # Animate parameter changes
        self.play(
            u_value.animate.set_value(-1),
            v_value.animate.set_value(-1.5),
            run_time=3
        )
        self.wait(1)
        
        self.play(
            u_value.animate.set_value(1.5),
            v_value.animate.set_value(0.5),
            run_time=3
        )
        self.wait(2)        
        
