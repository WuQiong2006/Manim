from manim import *

class TangentWithText(Scene):
    def construct(self):
        # 1. 创建坐标系和函数
        axes = Axes(x_range=[-3, 3], y_range=[-5, 5])
        func = axes.plot(lambda x: x**2, color=BLUE)
        self.add(axes, func)

        # 2. 创建控制切线位置的跟踪器
        x_tracker = ValueTracker(1)  # 初始值 x=1

        # 3. 动态更新的切线
        tangent = always_redraw(lambda: axes.get_secant_slope_group(
            x=x_tracker.get_value(),
            graph=func,
            dx=0.01,
            secant_line_color=RED,
            secant_line_length=4
        ))

        # 4. 动态文本：实时显示x_tracker的值
        # 使用 DecimalNumber 显示数值（更美观）
        x_value_text = always_redraw(lambda: DecimalNumber(
            x_tracker.get_value(),
            color=YELLOW,
            num_decimal_places=2  # 保留2位小数
        ).to_edge(UP).shift(LEFT * 3))

        # 添加静态标签（"x ="）
        x_label = Text("x =", font_size=24).next_to(x_value_text, LEFT, buff=0.2)
        x_label.match_color(x_value_text)

        # 5. 添加到场景
        self.add(tangent, x_value_text, x_label)

        # 6. 动画：移动切点并实时更新文本
        self.play(
            x_tracker.animate.set_value(-2),
            run_time=3,
            
        )
        self.play(
            x_tracker.animate.set_value(2),
            run_time=3
        )