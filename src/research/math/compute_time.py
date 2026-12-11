from manim import *
import numpy as np

class ComputationalTime(Scene):
    def construct(self):

######## PART 1: Whole Graph ########

        axes = Axes(
            x_range=[0, 1200, 200],
            y_range=[0, 1000, 100],
            x_length=11,
            y_length=5.5,
            axis_config={"include_numbers": True},
        )

        title = Text("Computational Time vs. CPU Core Count", font_size=32)
        title.to_edge(UP)

        x_label = Text("Cores").scale(0.6).next_to(axes.x_axis, DOWN, buff=0.25)
        y_label = Text("Time (d)").scale(0.6).rotate(PI / 2).next_to(axes.y_axis, LEFT, buff=0.25)
        VGroup(axes, x_label, y_label, title).move_to(ORIGIN)

        curve = axes.plot(lambda x: (21225 / x), x_range=[24, 1024, 0.5], use_smoothing=True, color=GREEN)

        coords_x = [24,32,64,96,192,256,384,512,768,1024]
        coords = [(x, 21225 / x) for x in coords_x]
        dots = VGroup(*[Dot(axes.c2p(x, y), color = YELLOW) for x, y in coords])

        self.play(Create(axes))
        self.play(Create(curve), Write(x_label), Write(y_label), Write(title))
        self.play(Create(dots))
        self.wait()

######## PART 2: Zoomed Graph ########

        new_axes = Axes(
            x_range=[200, 1200, 200],
            y_range=[0, 120, 20],
            x_length=axes.x_length,
            y_length=axes.y_length,
            axis_config={"include_numbers": True},
        )
        new_axes.shift(axes.x_axis.get_start() - new_axes.x_axis.get_start())

        new_curve = new_axes.plot(lambda x: 21225 / x, x_range=[256, 1024, 0.5], use_smoothing=True, color=GREEN)

        new_dots = VGroup(*[Dot(new_axes.c2p(x, y), color=YELLOW) for x, y in coords if 200 <= x <= 1200 and 0 <= y <= 120])

        self.play(
            ReplacementTransform(axes, new_axes),
            ReplacementTransform(curve, new_curve),
            ReplacementTransform(dots, new_dots),
            run_time=3,
            rate_func=smooth
        )
        self.wait()

######## PART 3: Point Labels ########

        zoomed_points = [(x, y) for x, y in coords if 256 <= x <= 1024]

        point_labels = VGroup()

        x0, y0 = zoomed_points[0]

        current_vertical_line = DashedLine(new_axes.c2p(x0, 0), new_axes.c2p(x0, y0), dash_length = 0.1, color=BLUE)
        current_horizontal_line = DashedLine(new_axes.c2p(200, y0), new_axes.c2p(x0, y0), dash_length = 0.1, color=BLUE)
        self.play(Create(current_vertical_line), Create(current_horizontal_line), run_time=1)

        first_label = Text(f"({x0}, {y0:.2f})", font_size=20).next_to(new_axes.c2p(x0, y0), UR, buff=0.1)
        point_labels.add(first_label)
        self.play(Write(first_label), run_time=0.5)

        for x, y in zoomed_points[1:]:
            new_vertical_line = DashedLine(new_axes.c2p(x, 0), new_axes.c2p(x, y), dash_length = 0.1, color=BLUE)
            new_horizontal_line = DashedLine(new_axes.c2p(200, y), new_axes.c2p(x, y), dash_length = 0.1, color=BLUE)
            self.play(
                ReplacementTransform(current_vertical_line, new_vertical_line),
                ReplacementTransform(current_horizontal_line, new_horizontal_line),
                run_time=1.5
            )

            new_label = Text(f"({x}, {y:.2f})", font_size=20).next_to(new_axes.c2p(x, y), UR, buff=0.1)
            point_labels.add(new_label)
            self.play(Write(new_label), run_time=0.5)

            current_vertical_line = new_vertical_line
            current_horizontal_line = new_horizontal_line
        
        self.play(FadeOut(current_vertical_line), FadeOut(current_horizontal_line), run_time=1)
        self.wait()
