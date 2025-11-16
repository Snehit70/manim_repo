from manim import *
import numpy as np

class FancyIndexingDemo(Scene):
    def construct(self):
        frame_counter = always_redraw(
            lambda: Text(
                f"Frame: {int(self.renderer.time * config.frame_rate)}",
                font_size=16,
                color=GREY_B
            ).to_corner(DR).shift(LEFT * 0.2 + UP * 0.2)
        )
        self.add(frame_counter)
        
        section_indicator = Text("", font_size=16, color=YELLOW_D).to_corner(DL).shift(RIGHT * 0.2 + UP * 0.2)
        self.add(section_indicator)
        
        
        section_indicator.become(Text("Section 2: Dataset", font_size=16, color=YELLOW_D).to_corner(DL).shift(RIGHT * 0.2 + UP * 0.2))
        ax = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 10, 2],
            x_length=5.5,
            y_length=5.5,
            axis_config={
                "include_tip": False,
                "include_numbers": True,
                "font_size": 18,
                "numbers_to_exclude": [0]
            }
        ).shift(DOWN * 0.3 + RIGHT * 0.5)
        
        # Add grid
        grid = NumberPlane(
            x_range=[0, 10, 1],
            y_range=[0, 10, 1],
            x_length=5.5,
            y_length=5.5,
            background_line_style={
                "stroke_color": GREY_C,
                "stroke_width": 0.8,
                "stroke_opacity": 0.4
            }
        ).shift(DOWN * 0.3 + RIGHT * 0.5)
        
        # Generate 50 points with positive correlation
        np.random.seed(42)
        x_vals = np.linspace(1, 9, 50) + np.random.randn(50) * 0.5
        y_vals = x_vals + np.random.randn(50) * 1.5
        X = np.column_stack([x_vals, y_vals])
        
        # Create dots for all points
        all_dots = VGroup()
        for point in X:
            if 0 <= point[0] <= 10 and 0 <= point[1] <= 10:
                dot = Dot(
                    ax.c2p(point[0], point[1]),
                    radius=0.045,
                    color=BLUE_C,
                    fill_opacity=0.85
                )
                all_dots.add(dot)
        
        dataset_label = Text(
            "50 data points", 
            font_size=30,
            color=BLUE_B,
            weight=SEMIBOLD
        ).to_edge(UP, buff=0.8)
        
        # Animation: Create grid and axes with smooth entrance
        self.play(
            Create(grid),
            Create(ax),
            run_time=1.2
        )
        self.play(
            LaggedStartMap(FadeIn, all_dots, lag_ratio=0.01, scale=0.5),
            Write(dataset_label),
            run_time=1.8
        )
        self.wait(1.8)
        self.play(FadeOut(dataset_label, shift=UP*0.3), run_time=0.6)
        self.wait(0.3)
        
        section_indicator.become(Text("Section 3: Fancy Indexing", font_size=16, color=YELLOW_D).to_corner(DL).shift(RIGHT * 0.2 + UP * 0.2))
        
        # First, fade out the graph temporarily
        self.play(
            FadeOut(grid),
            FadeOut(ax),
            FadeOut(all_dots),
            run_time=0.8
        )
        
        # Add title above code
        code_title = Text(
            "Fancy Indexing",
            font_size=32,
            color=YELLOW,
            weight=BOLD
        ).to_edge(UP, buff=0.8)
        
        self.play(FadeIn(code_title, shift=DOWN*0.3), run_time=0.7)
        
        code_string = """indices = np.random.choice(50, 15, replace=False)
selection = X[indices]"""
        
        rendered_code = Code(
            code_string=code_string,
            language="python",
            tab_width=4,
            background="window",
            formatter_style="monokai",
            add_line_numbers=False,
            background_config={
                "stroke_color": "#569CD6",
                "stroke_width": 2,
                "fill_color": "#1E1E1E",
                "fill_opacity": 0.95
            }
        ).move_to(ORIGIN).scale(1.2)
        
        self.play(Create(rendered_code), run_time=1.5)
        self.wait(2)
        
        self.play(
            FadeOut(code_title, shift=UP*0.3),
            FadeOut(rendered_code, scale=0.95),
            run_time=0.8
        )
        self.wait(0.3)
        
        # Bring back the graph centered
        self.play(
            FadeIn(grid),
            FadeIn(ax),
            FadeIn(all_dots),
            run_time=0.8
        )
        
        # Randomly select 15 indices
        num_dots = len(all_dots)
        indices = np.random.choice(num_dots, min(15, num_dots), replace=False)
        
        selecting_label = Text(
            "Selecting 15 random points...",
            font_size=28,
            color=YELLOW,
            weight=SEMIBOLD
        ).to_edge(UP, buff=0.7)
        
        self.play(FadeIn(selecting_label, shift=DOWN*0.2), run_time=0.5)
        
        # Highlight selected points with pulse effect
        selected_dots = VGroup()
        animations = []
        for idx in indices:
            dot = all_dots[idx]
            # Create a pulse effect
            pulse_circle = Circle(
                radius=0.15,
                color=YELLOW,
                stroke_width=2
            ).move_to(dot.get_center())
            
            new_dot = Dot(
                dot.get_center(),
                radius=0.07,
                color=ORANGE,
                fill_opacity=1,
                z_index=10
            )
            selected_dots.add(new_dot)
            animations.append(
                AnimationGroup(
                    FadeIn(pulse_circle, scale=0.5),
                    FadeOut(pulse_circle, scale=2),
                    FadeIn(new_dot, scale=1.5),
                    lag_ratio=0.3
                )
            )
        
        # Animation: Highlight selections with wave effect
        self.play(
            LaggedStart(*animations, lag_ratio=0.06), 
            run_time=2.5
        )
        self.play(FadeOut(selecting_label, shift=UP*0.2), run_time=0.5)
        self.wait(0.8)
        
        section_indicator.become(Text("Section 4: Visualization", font_size=16, color=YELLOW_D).to_corner(DL).shift(RIGHT * 0.2 + UP * 0.2))
        
        viz_label = Text(
            "Visualizing Selection",
            font_size=30,
            color=BLUE_B,
            weight=BOLD
        ).to_edge(UP, buff=0.7)
        
        self.play(FadeIn(viz_label, shift=DOWN*0.2), run_time=0.6)
        
        # Animation: Fade non-selected points smoothly
        self.play(
            all_dots.animate.set_opacity(0.2),
            run_time=1.2
        )
        
        circles = VGroup()
        for dot in selected_dots:
            circle = Circle(
                radius=0.2,
                color=BLACK,
                stroke_width=4
            ).move_to(dot.get_center())
            circles.add(circle)
        
        # Animation: Create circles with cascade effect
        self.play(
            LaggedStartMap(Create, circles, lag_ratio=0.05),
            run_time=2
        )
        self.wait(0.8)
        
        final_text = Text(
            "Perfect for train/test splits!",
            font_size=38,
            color=GREEN_C,
            weight=BOLD
        ).to_edge(UP, buff=0.7)
        
        # Animation: Smooth transition to final message
        self.play(
            FadeOut(viz_label, shift=UP*0.3),
            run_time=0.6
        )
        self.play(
            Write(final_text),
            run_time=1.2
        )
        self.wait(2.5)
        
