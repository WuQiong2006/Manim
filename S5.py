from manim import *

class S5(Scene):
    def construct(self):
        # 1. 创建一个箭头，代表向量a
        # 向量a的终点坐标
        vec_a_end = np.array([1*np.sqrt(3),1,  0])
        arrow_a = Arrow(ORIGIN, vec_a_end, buff=0, color=YELLOW)
        a_label = MathTex("a", color=YELLOW).move_to([1.2*np.sqrt(3),1.2,0])

        self.play(Create(arrow_a), Write(a_label))
        self.wait(0.5)

        # 随意缩放摇晃一下以向观众展示
        self.play(
            arrow_a.animate.scale(1.2),
            a_label.animate.scale(1.2),
            run_time=0.5
        )
        self.play(
            arrow_a.animate.scale(1/1.2),
            a_label.animate.scale(1/1.2),
            run_time=0.5
        )
        self.play(Wiggle(arrow_a), Wiggle(a_label), run_time=1)
        self.wait(1)

        # 2. 创建uv坐标轴
        # u轴指向左上，v轴指向右上
        # 我们可以通过旋转标准xy坐标轴得到uv轴
        xyaxes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3.5, 3.5, 1],
            x_length=10,
            y_length=7,
            axis_config={"include_numbers": False}
        )
        xyaxes_labels = xyaxes.get_axis_labels(x_label="x", y_label="y")

        uv_axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=8,
            y_length=8,
            axis_config={"include_numbers": False},
            x_axis_config={'color': BLUE},
            y_axis_config={'color': RED},
        )
        uvaxes_labels = uv_axes.get_axis_labels(x_label=MathTex("v", color=BLUE), y_label=MathTex("u", color=RED))
        uv_axes.rotate(-PI/6)
        uvaxes_labels.rotate(-PI/6, about_point=ORIGIN)

        # 从箭头的顶点引出两条虚线垂线
        # 获取uv轴的单位向量
        u_vec = uv_axes.get_x_axis().get_unit_vector()
        v_vec = uv_axes.get_y_axis().get_unit_vector()

        # 计算投影长度
        proj_u_len = np.dot(vec_a_end, u_vec)
        proj_v_len = np.dot(vec_a_end, v_vec)

        # 计算垂足
        foot_u = proj_u_len * u_vec
        foot_v = proj_v_len * v_vec

        # 创建垂线
        line_to_u = DashedLine(arrow_a.get_end(), foot_u, color=RED)
        line_to_v = DashedLine(arrow_a.get_end(), foot_v, color=BLUE)

        seca=Sector(
            start_angle=PI/6,
            angle=-PI/3,
            radius=0.5,
            fill_color=YELLOW,
            fill_opacity=0.5,
            stroke_color=YELLOW,
            stroke_width=2
        )
        da=MathTex(r'\alpha',color=YELLOW).shift(RIGHT*0.7).scale(0.7)
        
        v=MathTex(r'v=a\cos\alpha',color=BLUE).to_corner(UR)
        u=MathTex(r'u=a\sin\alpha',color=RED).next_to(v,DOWN)
        
        # 动画
        self.play(FadeIn(uv_axes), FadeIn(uvaxes_labels),Create(line_to_u), Create(line_to_v))
        self.wait(2)
        self.play(Create(seca))
        self.play(Write(da))
        self.wait(2)
        self.play(FadeOut(VGroup(seca,da)),Transform(line_to_v,v))
        self.wait()
        self.play(Transform(line_to_u,u))
        self.wait(2)

        secb=Sector(
            start_angle=PI/6,
            angle=-PI/6,
            radius=0.5,
            fill_color=YELLOW,
            fill_opacity=0.5,
            stroke_color=YELLOW,
            stroke_width=2
        )
        db=MathTex(r'\beta',color=YELLOW).move_to([0.7,0.2,0]).scale(0.7)
        line_to_y=DashedLine(arrow_a.get_end(),[np.sqrt(3),0,0])
        line_to_x=DashedLine(arrow_a.get_end(),[0,1,0])
        x=MathTex(r'x=a\cos\beta').move_to([4,1.7,0])
        y=MathTex(r'y=a\sin\beta').next_to(x,DOWN)
        self.play(FadeIn(xyaxes), FadeIn(xyaxes_labels),Create(line_to_y), Create(line_to_x))
        self.wait(2)
        self.play(Create(secb))
        self.play(Write(db))
        self.wait(2)
        self.play(FadeOut(VGroup(secb,db)),FadeTransformPieces(line_to_x,x))
        self.wait()
        self.play(FadeTransformPieces(line_to_y,y))
        self.wait(2)
        theta1=MathTex(r'\theta=\alpha-\beta').move_to([4,-1,0])
        theta2=MathTex(r'\beta=\alpha-\theta').move_to(theta1)
        secc=Sector(
            start_angle=-PI/6,
            angle=PI/6,
            radius=0.5,
            fill_color=YELLOW,
            fill_opacity=0.5,
            stroke_color=YELLOW,
            stroke_width=2
        )
        dc=MathTex(r'\theta',color=YELLOW).move_to([0.7,- 0.2,0]).scale(0.7)
        self.play(Write(theta1),Create(secc),Write(dc))
        self.wait()
        self.play(Transform(theta1,theta2))
        self.wait()
        g=VGroup(xyaxes,xyaxes_labels,uv_axes,uvaxes_labels,a_label,arrow_a)
        self.play(FadeOut(VGroup(theta1,theta2,secc,dc)),g.animate.to_edge(LEFT).scale(0.8))
        x2=MathTex(r'x=a\cos(\alpha-\theta)')
        x3=MathTex(r'x=a\cos\alpha\cos\theta+a\sin\alpha\sin\theta',substrings_to_isolate=[r'a\cos\alpha',r'a\sin\alpha'])
        x4=MathTex(r'x=\cos\theta\cdot v+\sin\theta\cdot u',substrings_to_isolate=['u','v']).set_color_by_tex('v', BLUE).set_color_by_tex('u', RED)
        xg=VGroup(x2,x3,x4).move_to([3.5,1.7,0])
        y2=MathTex(r'y=a\sin(\alpha-\theta)')
        y3=MathTex(r'y=a\sin\alpha\cos\theta-a\cos\alpha\sin\theta',substrings_to_isolate=[r'a\cos\alpha',r'a\sin\alpha'])
        y4=MathTex(r'y=-\sin\theta\cdot v+\cos\theta\cdot u',substrings_to_isolate=['u','v']).set_color_by_tex('v', BLUE).set_color_by_tex('u', RED)
        yg=VGroup(y2,y3,y4).next_to(xg,DOWN)
        self.play(FadeTransformPieces(x,x2),FadeTransformPieces(y,y2))
        self.play(FadeTransformPieces(x2,x3),FadeTransformPieces(y2,y3))
        x3_colored = x3.copy()
        x3_colored.set_color_by_tex(r'a\cos\alpha', BLUE)
        x3_colored.set_color_by_tex(r'a\sin\alpha', RED)

        y3_colored = y3.copy()
        y3_colored.set_color_by_tex(r'a\cos\alpha', BLUE)
        y3_colored.set_color_by_tex(r'a\sin\alpha', RED)

        self.play(Transform(x3, x3_colored), Transform(y3, y3_colored))
        self.wait()

        self.play(FadeTransformPieces(x3,x4),FadeTransformPieces(y3,y4))
        self.wait(2)
        g4=VGroup(x4,y4)
        x5=MathTex(r'x=\cos(-\theta)\cdot v+\sin(-\theta)\cdot u',substrings_to_isolate=['u','v']).set_color_by_tex('v', BLUE).set_color_by_tex('u', RED)
        y5=MathTex(r'y=-\sin(-\theta)\cdot v+\cos(-\theta)\cdot u',substrings_to_isolate=['u','v']).set_color_by_tex('v', BLUE).set_color_by_tex('u', RED)
        g5=VGroup(x5,y5).arrange(DOWN)
        x6=MathTex(r'x=\cos\theta\cdot v-\sin\theta\cdot u',substrings_to_isolate=['u','v']).set_color_by_tex('v', BLUE).set_color_by_tex('u', RED)
        y6=MathTex(r'y=\sin\theta\cdot v+\cos\theta\cdot u',substrings_to_isolate=['u','v']).set_color_by_tex('v', BLUE).set_color_by_tex('u', RED)
        gxy=VGroup(x6,y6).arrange(DOWN)
        rm=MathTex(r'\begin{pmatrix}\cos \theta   &-\sin \theta  \\ \sin \theta &\cos \theta\end{pmatrix}')
        self.play(FadeOut(VGroup(xyaxes,xyaxes_labels,uv_axes,uvaxes_labels,a_label,arrow_a,v,u,line_to_u,line_to_v)),g4.animate.move_to(ORIGIN))
        self.wait()
        self.play(FadeTransformPieces(x4,x5),FadeTransformPieces(y4,y5))
        self.wait()
        self.play(FadeTransformPieces(x5,x6),FadeTransformPieces(y5,y6))
        self.wait()
        self.play(Transform(gxy,rm))
        self.wait(2)

class S5_1(Scene):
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
        degree= MathTex(r"\theta", color=YELLOW).move_to([0.4,0.4* np.sqrt(3), 0]).scale(0.8)

        self.play(Create(xyaxes), Write(xyaxes_labels))
        self.wait(1)
        self.play(TransformFromCopy(VGroup(xyaxes,xyaxes_labels), VGroup(uvaxes,uvaxes_labels)),Create(sec))
        self.play(Write(degree))
        self.wait(2)
