from manim import *

class LemniscateAnimation(Scene):
    def construct(self):
        # 定义双扭线函数
        def lemniscate_func(t):
            x = np.cos(t) / (1 + np.sin(t)**2)
            y = np.sin(t) * np.cos(t) / (1 + np.sin(t)**2)
            return np.array([x, y, 0]) * 3

        # 创建路径
        lemniscate_path = ParametricFunction(
            lemniscate_func, t_range=np.array([0, 2 * PI])
        )

        # 创建蓝色的点和黑色的“橡皮擦”点
        blue_dot = Dot(color=BLUE, radius=0.05)
        black_dot = Dot(color=BLACK, radius=0.05)
        
        # 将点放在起点
        blue_dot.move_to(lemniscate_path.get_start())
        black_dot.move_to(lemniscate_path.get_start())
        self.add(blue_dot, black_dot)

        # 定义一个延迟的速率函数
        # trail_length_ratio 控制轨迹的可见长度
        trail_length_ratio = 0.2 # 将延迟调小，避免采样率问题
        def delayed_rate_func(alpha):
            # 将输入 alpha (0 to 1) 映射到 (0 to 1)
            # 但只有当 alpha > trail_length_ratio 时才开始
            return smooth(max(0, (alpha - trail_length_ratio) / (1 - trail_length_ratio)))

        # 循环播放动画
        for _ in range(4):
            # 为每次循环创建新的轨迹
            blue_trace = TracedPath(blue_dot.get_center, stroke_color=BLUE, stroke_width=4)
            black_trace = TracedPath(black_dot.get_center, stroke_color=BLACK, stroke_width=5)
            self.add(blue_trace, black_trace)

            self.play(
                MoveAlongPath(blue_dot, lemniscate_path, rate_func=smooth),
                MoveAlongPath(black_dot, lemniscate_path, rate_func=delayed_rate_func),
                run_time=3
            )

            # 移除旧轨迹，为下一次循环做准备
            self.remove(blue_trace, black_trace)
            # 将点重置回起点
            blue_dot.move_to(lemniscate_path.get_start())
            black_dot.move_to(lemniscate_path.get_start())

        self.wait()