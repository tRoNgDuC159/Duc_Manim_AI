from manim import *

BG     = "#0f0f0f"
ACCENT = "#58C4DD"
GOLD   = "#FFD700"
GREY   = "#888888"
WHITE  = "#EEEEEE"
RED    = "#FF6B6B"

class S2_ProblemSetup(Scene):
    """
    S2 — Problem Setup  (~90s)
    Agents in simulated environments → multi-task → limits of hand-crafted sims
    """

    def construct(self):
        self.camera.background_color = BG

        # ── 1. Section header ─────────────────────────────────────────────────
        header = self._make_header("The Old Approach")
        self.play(FadeIn(header, shift=UP*0.2), run_time=0.6)
        self.wait(0.5)

        # ── 2. Three simulator boxes appear ───────────────────────────────────
        sims = self._make_simulator_boxes()
        sims.shift(DOWN * 0.3)
        self.play(
            LaggedStart(*[FadeIn(s, shift=UP*0.2) for s in sims],
                        lag_ratio=0.25),
            run_time=1.2
        )
        self.wait(1.0)

        # ── 3. Multi-task result ──────────────────────────────────────────────
        result_line = Text(
            "A single transformer: 126% of human-level across Atari games",
            font="Liberation Sans", font_size=24, color=ACCENT
        )
        result_line.next_to(sims, DOWN, buff=0.5)
        self.play(FadeIn(result_line, shift=UP*0.2), run_time=0.7)
        self.wait(1.2)

        # ── 4. "But here's the problem" ───────────────────────────────────────
        self.play(FadeOut(sims), FadeOut(result_line), FadeOut(header),
                  run_time=0.5)

        problem_text = Text("But here's the problem.",
                            font="Liberation Sans", font_size=40,
                            color=RED, weight=BOLD)
        self.play(Write(problem_text), run_time=0.7)
        self.wait(0.6)

        # ── 5. Problem diagram: many envs → many simulators ───────────────────
        self.play(FadeOut(problem_text), run_time=0.4)
        self._show_scalability_problem()

        self.wait(0.5)

        # ── 6. Conclusion line ────────────────────────────────────────────────
        conclusion = Text(
            "That doesn't scale.  We need something bigger.",
            font="Liberation Sans", font_size=32,
            color=GOLD, weight=BOLD
        )
        self.play(Write(conclusion), run_time=1.0)
        self.wait(25.0)  # hold until VO ends

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _make_header(self, label: str) -> Mobject:
        title = Text(label, font="Liberation Sans",
                     font_size=36, color=WHITE, weight=BOLD)
        line  = Line(LEFT*3.5, RIGHT*3.5, color=ACCENT, stroke_width=2)
        line.next_to(title, DOWN, buff=0.12)
        return VGroup(title, line).move_to(UP*3.0)

    def _make_simulator_boxes(self) -> VGroup:
        specs = [
            ("MuJoCo", "Physics / Locomotion", ACCENT),
            ("Atari",  "Games / Policies",     GOLD),
            ("PyBullet","Robotics / Control",  "#A8FF78"),
        ]
        boxes = VGroup()
        for name, desc, color in specs:
            rect  = RoundedRectangle(corner_radius=0.15,
                                     width=3.0, height=1.6,
                                     color=color, fill_opacity=0.08,
                                     stroke_width=1.5)
            label = Text(name, font="Liberation Sans",
                         font_size=26, color=color, weight=BOLD)
            sub   = Text(desc, font="Liberation Sans",
                         font_size=16, color=GREY)
            label.move_to(rect.get_center() + UP*0.25)
            sub.move_to(rect.get_center() + DOWN*0.25)
            boxes.add(VGroup(rect, label, sub))
        boxes.arrange(RIGHT, buff=0.5)
        return boxes

    def _show_scalability_problem(self):
        # Environments column
        envs = ["Kitchen", "Warehouse", "Hospital", "Outdoor", "..."]
        env_labels = VGroup(*[
            Text(e, font="Liberation Sans", font_size=22, color=GREY)
            for e in envs
        ]).arrange(DOWN, buff=0.3).move_to(LEFT*4)

        # Arrow
        arrow = Arrow(LEFT*2.0, RIGHT*1.5, color=ACCENT, stroke_width=2.5)

        # "Need 1 simulator each" boxes
        sim_labels = VGroup(*[
            self._small_box(f"Simulator #{i+1}", color=RED)
            for i in range(4)
        ]).arrange(DOWN, buff=0.2).move_to(RIGHT*3.5)

        dots = Text("...", font="Liberation Sans", font_size=28, color=GREY)
        dots.next_to(sim_labels, DOWN, buff=0.1)

        caption = Text("Hand-crafted. Narrow. Expensive.",
                       font="Liberation Sans", font_size=22, color=RED)
        caption.to_edge(DOWN, buff=0.5)

        self.play(
            LaggedStart(*[FadeIn(e, shift=RIGHT*0.2) for e in env_labels],
                        lag_ratio=0.15),
            run_time=0.9
        )
        self.play(GrowArrow(arrow), run_time=0.5)
        self.play(
            LaggedStart(*[FadeIn(s, shift=LEFT*0.2) for s in sim_labels],
                        lag_ratio=0.15),
            FadeIn(dots),
            run_time=0.9
        )
        self.play(FadeIn(caption, shift=UP*0.2), run_time=0.5)
        self.wait(1.5)
        self.play(
            FadeOut(VGroup(env_labels, arrow, sim_labels, dots, caption)),
            run_time=0.6
        )

    def _small_box(self, label: str, color=ACCENT) -> Mobject:
        rect = RoundedRectangle(corner_radius=0.1, width=2.8, height=0.55,
                                color=color, fill_opacity=0.1, stroke_width=1.2)
        text = Text(label, font="Liberation Sans", font_size=18, color=color)
        text.move_to(rect.get_center())
        return VGroup(rect, text)