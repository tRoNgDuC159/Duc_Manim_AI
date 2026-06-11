from manim import *

BG     = "#0f0f0f"
ACCENT = "#58C4DD"
GOLD   = "#FFD700"
GREY   = "#888888"
WHITE  = "#EEEEEE"
GREEN  = "#A8FF78"
RED    = "#FF6B6B"
ORANGE = "#FFA552"


# ══════════════════════════════════════════════════════════════════════════════
class S6_Evaluating(Scene):
    """
    S6 — Using World Models: Evaluating Policies  (~90s)
    Replace real robot / software sim → use world model; false pos/neg analysis
    """

    def construct(self):
        self.camera.background_color = BG

        self._show_problem()
        self._show_three_options()
        self._show_pipeline()
        self._show_failure_modes()

    def _show_problem(self):
        q = Text("How do you evaluate a policy\nbefore deploying it?",
                 font="Liberation Sans", font_size=36,
                 color=WHITE, weight=BOLD, line_spacing=1.4)
        self.play(Write(q), run_time=0.9)
        self.wait(0.8)
        self.play(FadeOut(q), run_time=0.4)

        opts = [
            ("Real Robot", '"My lab has 5 PhD students\nand 1 robot.\nAnd the robot broke."',
             RED,   "✗ Expensive & fragile"),
            ("Software Sim", "Runs fast,\nfully controllable",
             GOLD,  "✗ Poor correlation"),
            ("World Model", "Learned from\ninternet-scale video",
             GREEN, "✓ Realistic & scalable"),
        ]

        cols = VGroup()
        for title, quote, color, verdict in opts:
            rect = RoundedRectangle(corner_radius=0.15, width=3.2, height=3.2,
                                    color=color, fill_opacity=0.07,
                                    stroke_width=1.5)
            t    = Text(title, font="Liberation Sans",
                        font_size=21, color=color, weight=BOLD)
            q_t  = Text(quote, font="Liberation Sans",
                        font_size=15, color=GREY, line_spacing=1.3)
            v    = Text(verdict, font="Liberation Sans",
                        font_size=15, color=color)
            t.move_to(rect.get_top() + DOWN*0.42)
            q_t.move_to(rect.get_center())
            v.move_to(rect.get_bottom() + UP*0.35)
            cols.add(VGroup(rect, t, q_t, v))

        cols.arrange(RIGHT, buff=0.3)
        cols.move_to(ORIGIN)

        self.play(
            LaggedStart(*[FadeIn(c, shift=UP*0.2) for c in cols],
                        lag_ratio=0.3),
            run_time=1.0
        )
        self.wait(1.5)
        self.play(FadeOut(cols), run_time=0.5)

    def _show_three_options(self):
        pass  # merged into _show_problem for brevity

    def _show_pipeline(self):
        header = Text("Evaluation Pipeline",
                      font="Liberation Sans", font_size=30,
                      color=WHITE, weight=BOLD)
        header.to_edge(UP, buff=0.7)
        self.play(FadeIn(header), run_time=0.5)

        # Rollout π → [Real env | World model] → VLM reward → Agree?
        nodes = ["Rollout  π",
                 "Real Env\n(ground truth)",
                 "World Model\n(generated)",
                 "VLM Reward",
                 "Agree?"]
        colors = [ACCENT, GREEN, GOLD, PURPLE := "#C77DFF", WHITE]

        row = VGroup()
        for i, (lbl, col) in enumerate(zip(nodes, colors)):
            rect = RoundedRectangle(corner_radius=0.12, width=2.1, height=1.0,
                                    color=col, fill_opacity=0.08,
                                    stroke_width=1.3)
            text = Text(lbl, font="Liberation Sans",
                        font_size=16, color=col, line_spacing=1.2)
            text.move_to(rect.get_center())
            node_grp = VGroup(rect, text)
            if i > 0:
                arr = Arrow(ORIGIN, RIGHT*0.45, color=GREY,
                            stroke_width=2, tip_length=0.14)
                row.add(arr)
            row.add(node_grp)

        row.arrange(RIGHT, buff=0.1)
        row.next_to(header, DOWN, buff=0.7)

        self.play(FadeIn(row), run_time=1.0)
        self.wait(1.5)
        self.play(FadeOut(VGroup(header, row)), run_time=0.5)

    def _show_failure_modes(self):
        title = Text("Known failure modes",
                     font="Liberation Sans", font_size=28,
                     color=WHITE, weight=BOLD)
        title.to_edge(UP, buff=0.7)
        self.play(FadeIn(title), run_time=0.4)

        cases = [
            ("In-distribution policy",  "False Negative",
             "World model overly optimistic", RED),
            ("Out-of-distribution (noisy)", "False Positive",
             "World model still too confident", ORANGE),
        ]

        boxes = VGroup()
        for cond, err, desc, color in cases:
            rect = RoundedRectangle(corner_radius=0.15, width=7.0, height=1.9,
                                    color=color, fill_opacity=0.07,
                                    stroke_width=1.5)
            c    = Text(cond, font="Liberation Sans",
                        font_size=19, color=color, weight=BOLD)
            e    = Text(err,  font="Liberation Sans",
                        font_size=17, color=WHITE)
            d    = Text(desc, font="Liberation Sans",
                        font_size=15, color=GREY)
            # Stack vertically centered inside rect
            grp = VGroup(c, e, d).arrange(DOWN, buff=0.15)
            grp.move_to(rect.get_center())
            boxes.add(VGroup(rect, grp))

        boxes.arrange(DOWN, buff=0.4)
        boxes.next_to(title, DOWN, buff=0.5)

        takeaway = Text(
            "Understanding failure modes makes the approach honest — and useful.",
            font="Liberation Sans", font_size=20, color=ACCENT
        )
        takeaway.next_to(boxes, DOWN, buff=0.5)

        self.play(
            LaggedStart(*[FadeIn(b, shift=RIGHT*0.2) for b in boxes],
                        lag_ratio=0.3),
            run_time=0.9
        )
        self.play(FadeIn(takeaway, shift=UP*0.2), run_time=0.6)
        self.wait(17.0)  # hold until VO ends


# ══════════════════════════════════════════════════════════════════════════════
class S7_Improving(Scene):
    """
    S7 — Improving World Models  (~90s)
    RL in world model: UniSim-RL 0.81 vs VLA-BC 0.58
    VLM + execution feedback loop
    """

    def construct(self):
        self.camera.background_color = BG

        self._show_precedent()
        self._show_rl_loop()
        self._show_results_bar()
        self._show_feedback_loop()

    def _show_precedent(self):
        title = Text("We know how to improve policies in simulators.",
                     font="Liberation Sans", font_size=30,
                     color=WHITE, weight=BOLD)
        title.to_edge(UP, buff=0.8)
        self.play(FadeIn(title), run_time=0.5)

        games = VGroup(*[
            Text(g, font="Liberation Sans", font_size=26, color=GOLD)
            for g in ["AlphaGo", "AlphaStar", "OpenAI Five"]
        ]).arrange(RIGHT, buff=0.9)

        label = Text("→ superhuman performance via RL",
                     font="Liberation Sans", font_size=22, color=GREY)
        label.next_to(games, DOWN, buff=0.3)

        q = Text("Can we do the same — for real-world tasks — inside a world model?",
                 font="Liberation Sans", font_size=24, color=ACCENT)
        q.next_to(label, DOWN, buff=0.5)

        self.play(FadeIn(games), run_time=0.6)
        self.play(FadeIn(label), FadeIn(q, shift=UP*0.2), run_time=0.7)
        self.wait(1.2)
        self.play(FadeOut(VGroup(title, games, label, q)), run_time=0.5)

    def _show_rl_loop(self):
        header = Text("RL Loop inside the World Model",
                      font="Liberation Sans", font_size=28,
                      color=WHITE, weight=BOLD)
        header.to_edge(UP, buff=0.7)
        self.play(FadeIn(header), run_time=0.4)

        # Nodes
        nodes_data = [
            ("Rollout  π",    ACCENT),
            ("World\nModel",  GOLD),
            ("VLM\nReward",   "#C77DFF"),
            ("Policy\nUpdate ∇θ", GREEN),
        ]
        positions = [LEFT*3.5, LEFT*1.0, RIGHT*1.5, RIGHT*4.0]
        nodes = VGroup()
        for (lbl, col), pos in zip(nodes_data, positions):
            rect = RoundedRectangle(corner_radius=0.12, width=2.0, height=1.0,
                                    color=col, fill_opacity=0.1, stroke_width=1.5)
            text = Text(lbl, font="Liberation Sans",
                        font_size=17, color=col, line_spacing=1.2)
            rect.move_to(pos)
            text.move_to(pos)
            nodes.add(VGroup(rect, text))

        arrows = VGroup(
            Arrow(positions[0]+RIGHT*1.1, positions[1]+LEFT*1.1,
                  color=GREY, stroke_width=2, tip_length=0.15),
            Arrow(positions[1]+RIGHT*1.1, positions[2]+LEFT*1.1,
                  color=GREY, stroke_width=2, tip_length=0.15),
            Arrow(positions[2]+RIGHT*1.1, positions[3]+LEFT*1.1,
                  color=GREY, stroke_width=2, tip_length=0.15),
        )
        # Feedback loop arc below the nodes
        feedback = ArcBetweenPoints(
            positions[3] + DOWN*0.6,
            positions[0] + DOWN*0.6,
            angle=PI * 0.6,
            color=ACCENT,
            stroke_width=2,
        )
        feedback_tip = Arrow(
            positions[0] + DOWN*0.6 + RIGHT*0.01,
            positions[0] + DOWN*0.55,
            color=ACCENT, stroke_width=2, tip_length=0.15, buff=0
        )

        grad_label = MathTex(r"\nabla_\theta \pi_\theta(a|s) R",
                             font_size=28, color=GREEN)
        grad_label.next_to(header, DOWN, buff=0.3).shift(RIGHT*1.5)

        self.play(FadeIn(nodes), run_time=0.7)
        self.play(
            LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2),
            run_time=0.9
        )
        self.play(Create(feedback), GrowArrow(feedback_tip), run_time=0.6)
        self.play(Write(grad_label), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(VGroup(header, nodes, arrows, feedback,
                                 feedback_tip, grad_label)),
                  run_time=0.5)

    def _show_results_bar(self):
        title = Text("Results: Real-World Manipulation Tasks",
                     font="Liberation Sans", font_size=28,
                     color=WHITE, weight=BOLD)
        title.to_edge(UP, buff=0.7)
        self.play(FadeIn(title), run_time=0.5)

        ax = Axes(
            x_range=[0, 2, 1],
            y_range=[0, 1.0, 0.2],
            x_length=5,
            y_length=3.2,
            axis_config={"color": GREY, "stroke_width": 1.5},
            y_axis_config={"include_numbers": True,
                           "numbers_to_include": [0.2, 0.4, 0.6, 0.8, 1.0],
                           "font_size": 16},
        )
        ax.move_to(LEFT*1.5 + DOWN*0.3)

        bar1 = ax.get_area(ax.plot(lambda x: 0.58, x_range=[0.1, 0.9]),
                           x_range=[0.1, 0.9], color=GREY, opacity=0.7)
        bar2 = ax.get_area(ax.plot(lambda x: 0.81, x_range=[1.1, 1.9]),
                           x_range=[1.1, 1.9], color=ACCENT, opacity=0.8)

        # Labels ABOVE bars
        label1 = Text("VLA-BC\n0.58", font="Liberation Sans",
                      font_size=16, color=GREY, line_spacing=1.2)
        label2 = Text("UniSim-RL\n0.81", font="Liberation Sans",
                      font_size=16, color=ACCENT, weight=BOLD, line_spacing=1.2)
        label1.next_to(ax.c2p(0.5, 0.58), UP, buff=0.12)
        label2.next_to(ax.c2p(1.5, 0.81), UP, buff=0.12)

        y_label = Text("Success Rate", font="Liberation Sans",
                       font_size=16, color=GREY).rotate(PI/2)
        y_label.next_to(ax, LEFT, buff=0.3)

        # improve text on the RIGHT side, vertically centered
        improve = Text("+40%\nwithout touching\nthe real robot",
                       font="Liberation Sans", font_size=22,
                       color=GOLD, weight=BOLD, line_spacing=1.4)
        improve.move_to(RIGHT*4.5)

        self.play(Create(ax), FadeIn(y_label), run_time=0.6)
        self.play(FadeIn(bar1), FadeIn(label1), run_time=0.5)
        self.play(FadeIn(bar2), FadeIn(label2), run_time=0.5)
        self.play(FadeIn(improve, shift=LEFT*0.3), run_time=0.5)
        self.wait(1.8)
        self.play(FadeOut(VGroup(title, ax, bar1, bar2,
                                 label1, label2, y_label, improve)),
                  run_time=0.6)

    def _show_feedback_loop(self):
        title = Text("Closing the Loop: Feedback",
                     font="Liberation Sans", font_size=30,
                     color=WHITE, weight=BOLD)
        title.to_edge(UP, buff=0.7)
        self.play(FadeIn(title), run_time=0.4)

        items = [
            ("VLM Feedback",       "Self-correct via DPO for video generation",  GOLD),
            ("Execution Feedback", "Iterative data collection — DAgger / STaR",   GREEN),
        ]

        rows = VGroup()
        for label, desc, color in items:
            rect = RoundedRectangle(corner_radius=0.12, width=9.0, height=1.1,
                                    color=color, fill_opacity=0.08, stroke_width=1.3)
            lbl = Text(label, font="Liberation Sans",
                       font_size=20, color=color, weight=BOLD)
            dsc = Text(desc,  font="Liberation Sans",
                       font_size=18, color=GREY)
            content = VGroup(lbl, dsc).arrange(RIGHT, buff=0.5)
            content.move_to(rect.get_center())
            # Clamp if overflows rect width
            if content.width > rect.width - 0.3:
                content.scale_to_fit_width(rect.width - 0.4)
            rows.add(VGroup(rect, content))

        rows.arrange(DOWN, buff=0.35)
        rows.next_to(title, DOWN, buff=0.55)

        self.play(
            LaggedStart(*[FadeIn(r, shift=RIGHT*0.15) for r in rows],
                        lag_ratio=0.35),
            run_time=0.9
        )
        self.wait(38.0)  # hold until VO ends


# ══════════════════════════════════════════════════════════════════════════════
class S8_Closing(Scene):
    """
    S8 — Final Remarks  (~60s)
    Universal environment dream + safety
    """

    def construct(self):
        self.camera.background_color = BG

        self._show_dream()
        self._show_pillars()
        self._show_safety()
        self._show_end_card()

    def _show_dream(self):
        dream = Text("The Dream",
                     font="Liberation Sans", font_size=52,
                     color=ACCENT, weight=BOLD)
        sub   = Text("A universal environment for agents.",
                     font="Liberation Sans", font_size=30, color=WHITE)
        sub.next_to(dream, DOWN, buff=0.4)

        self.play(FadeIn(dream, shift=UP*0.3), run_time=0.7)
        self.play(FadeIn(sub, shift=UP*0.2),   run_time=0.6)
        self.wait(1.2)
        self.play(FadeOut(VGroup(dream, sub)), run_time=0.5)

    def _show_pillars(self):
        header = Text("Key: World Models",
                      font="Liberation Sans", font_size=32,
                      color=WHITE, weight=BOLD)
        header.to_edge(UP, buff=0.7)
        self.play(FadeIn(header), run_time=0.4)

        pillars = [
            ("Broad Data",        "Useful signals from\ninternet-scale video",    ACCENT),
            ("Counterfactuals",   "Simulate different\noutcomes",                  GOLD),
            ("Long-Horizon Plan", "Language + video at\nmultiple abstraction levels", GREEN),
        ]

        boxes = VGroup()
        for title, desc, color in pillars:
            rect = RoundedRectangle(corner_radius=0.15, width=3.6, height=2.4,
                                    color=color, fill_opacity=0.08,
                                    stroke_width=1.5)
            t    = Text(title, font="Liberation Sans",
                        font_size=19, color=color, weight=BOLD)
            d    = Text(desc,  font="Liberation Sans",
                        font_size=15, color=GREY, line_spacing=1.3)
            content = VGroup(t, d).arrange(DOWN, buff=0.25)
            content.move_to(rect.get_center())
            boxes.add(VGroup(rect, content))

        boxes.arrange(RIGHT, buff=0.4)
        boxes.next_to(header, DOWN, buff=0.5)

        self.play(
            LaggedStart(*[FadeIn(b, shift=UP*0.2) for b in boxes],
                        lag_ratio=0.25),
            run_time=1.0
        )
        self.wait(1.5)
        self.play(FadeOut(VGroup(header, boxes)), run_time=0.5)

    def _show_safety(self):
        SAFETY_RED = "#FF6B6B"
        warn = Text("Think about safety.",
                    font="Liberation Sans", font_size=42,
                    color=SAFETY_RED, weight=BOLD)
        self.play(Write(warn), run_time=0.8)
        self.wait(0.4)

        lines = [
            "Any video on your screen could be generated by a world model.",
            "The line between simulation and reality is already blurring.",
            "Safety must be part of the conversation from the beginning.",
        ]
        notes = VGroup(*[
            Text(l, font="Liberation Sans", font_size=21, color=GREY)
            for l in lines
        ]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        notes.next_to(warn, DOWN, buff=0.5)

        self.play(
            LaggedStart(*[FadeIn(n, shift=UP*0.15) for n in notes],
                        lag_ratio=0.3),
            run_time=0.9
        )
        self.wait(1.8)
        self.play(FadeOut(VGroup(warn, notes)), run_time=0.6)

    def _show_end_card(self):
        title = Text("Scaling World Models for Agents",
                     font="Liberation Sans", font_size=40,
                     color=WHITE, weight=BOLD)
        line  = Line(LEFT*4, RIGHT*4, color=ACCENT, stroke_width=2)
        line.next_to(title, DOWN, buff=0.15)

        ref = Text("CVPR 2025  ·  Sherry Yang  ·  Tutorial 35905",
                   font="Liberation Sans", font_size=20, color=GREY)
        ref.next_to(line, DOWN, buff=0.4)

        self.play(
            FadeIn(title, shift=UP*0.3),
            GrowFromCenter(line),
            run_time=0.8
        )
        self.play(FadeIn(ref), run_time=0.5)
        self.wait(32.0)  # hold until VO ends