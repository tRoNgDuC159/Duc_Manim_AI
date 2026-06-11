from manim import *

BG     = "#0f0f0f"
ACCENT = "#58C4DD"
GOLD   = "#FFD700"
GREY   = "#888888"
WHITE  = "#EEEEEE"
GREEN  = "#A8FF78"

class S3_BigShift(Scene):
    """
    S3 — The Big Shift  (~90s)
    World model formula + what's different now: data scale + video gen architecture
    """

    def construct(self):
        self.camera.background_color = BG

        # ── 1. World model formula ────────────────────────────────────────────
        self._show_formula()

        # ── 2. Early models — limited ─────────────────────────────────────────
        self._show_early_models()

        # ── 3. "What's different now?" ────────────────────────────────────────
        self._show_what_changed()

        # ── 4. Result: single world model across environments ─────────────────
        self._show_result()

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _show_formula(self):
        question = Text("The concept of a world model is simple.",
                        font="Liberation Sans", font_size=30, color=GREY)
        question.to_edge(UP, buff=0.8)
        self.play(FadeIn(question, shift=UP*0.2), run_time=0.7)

        # Formula using MathTex
        formula = MathTex(
            r"\mathbf{o}' \sim \hat{T}(\mathbf{o},\, \mathbf{a})",
            font_size=72, color=WHITE
        )

        label_o_prime = Text("Next frame", font="Liberation Sans",
                             font_size=18, color=ACCENT)
        label_o       = Text("Current obs", font="Liberation Sans",
                             font_size=18, color=GOLD)
        label_a       = Text("Action", font="Liberation Sans",
                             font_size=18, color=GREEN)

        label_o_prime.next_to(formula, UP, buff=0.4).shift(LEFT*2.0)
        label_o.next_to(formula, DOWN, buff=0.4).shift(LEFT*0.6)
        label_a.next_to(formula, DOWN, buff=0.4).shift(RIGHT*0.8)

        arr1 = Arrow(label_o_prime.get_bottom(), formula.get_top() + LEFT*0.5,
                     color=ACCENT, stroke_width=1.5, buff=0.05, tip_length=0.15)
        arr2 = Arrow(label_o.get_top(), formula.get_bottom() + LEFT*0.2,
                     color=GOLD,  stroke_width=1.5, buff=0.05, tip_length=0.15)
        arr3 = Arrow(label_a.get_top(), formula.get_bottom() + RIGHT*0.6,
                     color=GREEN, stroke_width=1.5, buff=0.05, tip_length=0.15)

        self.play(Write(formula), run_time=1.0)
        self.play(
            FadeIn(label_o_prime), GrowArrow(arr1),
            FadeIn(label_o),       GrowArrow(arr2),
            FadeIn(label_a),       GrowArrow(arr3),
            run_time=0.8
        )
        self.wait(1.5)
        self.play(
            FadeOut(VGroup(question, formula, label_o_prime, label_o,
                           label_a, arr1, arr2, arr3)),
            run_time=0.6
        )

    def _show_early_models(self):
        title = Text("Early world models existed…",
                     font="Liberation Sans", font_size=34, color=WHITE)
        title.to_edge(UP, buff=0.8)
        self.play(FadeIn(title), run_time=0.5)

        entries = [
            ("Ha & Schmidhuber 2018", "Recurrent World Models", GREY),
            ("DreamerV2  2020",       "Latent Imagination",     GREY),
        ]
        rows = VGroup()
        for year_label, desc, color in entries:
            dot   = Dot(radius=0.07, color=ACCENT)
            yl    = Text(year_label, font="Liberation Sans",
                         font_size=22, color=ACCENT)
            dl    = Text(desc, font="Liberation Sans",
                         font_size=22, color=color)
            row   = VGroup(dot, yl, dl).arrange(RIGHT, buff=0.25)
            rows.add(row)
        rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        rows.move_to(ORIGIN + LEFT*1.5)

        limit = Text("But limited to narrow, hand-crafted domains.",
                     font="Liberation Sans", font_size=24, color=GOLD)
        limit.next_to(rows, DOWN, buff=0.55)

        self.play(
            LaggedStart(*[FadeIn(r, shift=RIGHT*0.2) for r in rows],
                        lag_ratio=0.3),
            run_time=0.9
        )
        self.play(FadeIn(limit, shift=UP*0.2), run_time=0.6)
        self.wait(1.2)
        self.play(FadeOut(VGroup(title, rows, limit)), run_time=0.5)

    def _show_what_changed(self):
        q = Text("So what's different now?",
                 font="Liberation Sans", font_size=40,
                 color=WHITE, weight=BOLD)
        self.play(Write(q), run_time=0.7)
        self.wait(0.5)
        self.play(q.animate.to_edge(UP, buff=0.8).scale(0.75), run_time=0.5)

        # Two columns
        col1 = self._make_column(
            "① Internet-Scale Data",
            ["ImageNet", "Common Crawl", "YouTube", "Billions of hours…"],
            ACCENT
        )
        col2 = self._make_column(
            "② Scalable Video Generation",
            ["3D UNet / DiT", "Classifier-free guidance",
             "Cascaded super-resolution", "Veo-2 · GAIA-2 · Genie-2"],
            GOLD
        )
        col1.move_to(LEFT*3.2 + DOWN*0.3)
        col2.move_to(RIGHT*3.2 + DOWN*0.3)

        plus = Text("+", font="Liberation Sans", font_size=52,
                    color=WHITE, weight=BOLD)
        plus.move_to(ORIGIN + DOWN*0.3)

        self.play(
            FadeIn(col1, shift=RIGHT*0.3),
            FadeIn(col2, shift=LEFT*0.3),
            Write(plus),
            run_time=1.0
        )
        self.wait(1.8)
        self.play(FadeOut(VGroup(q, col1, col2, plus)), run_time=0.6)

    def _show_result(self):
        result = Text("A single world model\nthat works across environments.",
                      font="Liberation Sans", font_size=38,
                      color=WHITE, weight=BOLD, line_spacing=1.4)
        sub = Text("Not hand-crafted. Learned.",
                   font="Liberation Sans", font_size=28, color=ACCENT)
        sub.next_to(result, DOWN, buff=0.5)

        self.play(FadeIn(result, shift=UP*0.3), run_time=0.8)
        self.play(FadeIn(sub, shift=UP*0.2), run_time=0.6)
        self.wait(35.0)  # hold until VO ends

    def _make_column(self, title_str: str, items: list, color) -> VGroup:
        title = Text(title_str, font="Liberation Sans",
                     font_size=22, color=color, weight=BOLD)
        line  = Line(LEFT*1.8, RIGHT*1.8, color=color,
                     stroke_width=1.5).next_to(title, DOWN, buff=0.12)
        rows  = VGroup(*[
            Text(f"· {item}", font="Liberation Sans",
                 font_size=19, color=GREY)
            for item in items
        ]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        rows.next_to(line, DOWN, buff=0.25)
        return VGroup(title, line, rows)