from manim import *

BG     = "#0f0f0f"
ACCENT = "#58C4DD"
GOLD   = "#FFD700"
GREY   = "#888888"
WHITE  = "#EEEEEE"
GREEN  = "#A8FF78"
PURPLE = "#C77DFF"

class S4_Building(Scene):
    """
    S4 — Building World Models  (~120s)
    Dataset: 21M video-action pairs; action conditioning design choice
    """

    def construct(self):
        self.camera.background_color = BG

        self._show_key_insight()
        self._show_data_types()
        self._show_scale()
        self._show_action_conditioning()

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _show_key_insight(self):
        insight = Text(
            "Key insight: any time-aligned\nvideo-action pair is training data.",
            font="Liberation Sans", font_size=36,
            color=WHITE, weight=BOLD, line_spacing=1.4
        )
        self.play(Write(insight, run_time=1.2))
        self.wait(1.5)
        self.play(FadeOut(insight), run_time=0.5)

    def _show_data_types(self):
        specs = [
            ("Text-Video",   "A person cutting a pepper",
             "→ language description", ACCENT),
            ("Robot Control","Robot arm moving",
             "→ Δx, Δy coordinates",   GOLD),
            ("Camera",       "360° pan",
             "→ rotation command",     GREEN),
            ("Keyboard",     "Game character",
             "→ key press sequence",   PURPLE),
        ]

        rows = VGroup()
        for dtype, example, action, color in specs:
            rect  = RoundedRectangle(corner_radius=0.12,
                                     width=9.0, height=0.78,
                                     color=color, fill_opacity=0.07,
                                     stroke_width=1.2)
            label = Text(dtype, font="Liberation Sans",
                         font_size=20, color=color, weight=BOLD)
            ex    = Text(example, font="Liberation Sans",
                         font_size=18, color=GREY)
            act   = Text(action, font="Liberation Sans",
                         font_size=18, color=WHITE)
            label.move_to(rect.get_left() + RIGHT*1.2)
            ex.move_to(rect.get_center() + LEFT*0.5)
            act.move_to(rect.get_right() + LEFT*1.8)
            rows.add(VGroup(rect, label, ex, act))

        rows.arrange(DOWN, buff=0.22)
        rows.move_to(DOWN*0.3)

        self.play(
            LaggedStart(*[FadeIn(r, shift=RIGHT*0.15) for r in rows],
                        lag_ratio=0.2),
            run_time=1.2
        )
        self.wait(1.5)
        self.play(FadeOut(rows), run_time=0.5)

    def _show_scale(self):
        # Timeline arrow + data stats
        arrow = Arrow(LEFT*5.5, RIGHT*5.5, color=ACCENT,
                      stroke_width=2.5, tip_length=0.22)
        time_label = Text("Time", font="Liberation Sans",
                          font_size=22, color=GREY)
        time_label.next_to(arrow, DOWN, buff=0.15)

        stats = VGroup(
            self._stat_box("21M", "video-action pairs", ACCENT),
            self._stat_box("512", "TPUs", GOLD),
            self._stat_box("20",  "days training",      GREEN),
        ).arrange(RIGHT, buff=0.8)
        stats.move_to(UP*1.2)

        self.play(GrowArrow(arrow), FadeIn(time_label), run_time=0.7)
        self.play(
            LaggedStart(*[FadeIn(s, shift=DOWN*0.2) for s in stats],
                        lag_ratio=0.25),
            run_time=0.9
        )
        self.wait(1.5)
        self.play(FadeOut(VGroup(arrow, time_label, stats)), run_time=0.5)

    def _show_action_conditioning(self):
        header = Text("Action Conditioning: a design choice",
                      font="Liberation Sans", font_size=32,
                      color=WHITE, weight=BOLD)
        header.to_edge(UP, buff=0.7)
        self.play(FadeIn(header), run_time=0.5)

        # Question
        q = Text("How do you feed continuous control actions into the model?",
                 font="Liberation Sans", font_size=24, color=GREY)
        q.next_to(header, DOWN, buff=0.4)
        self.play(FadeIn(q, shift=UP*0.2), run_time=0.6)
        self.wait(0.5)

        # Two options
        opt_a = self._option_box(
            "Text Embeddings",
            "LLM / CLIP / T5",
            "✓ Simple cases\n✗ Loses precision",
            GOLD, good=False
        )
        opt_b = self._option_box(
            "Raw Continuous Vector",
            "Linear projection layer",
            "✓ Preserves precision\n✓ Multi-object tasks",
            GREEN, good=True
        )
        opts = VGroup(opt_a, opt_b).arrange(RIGHT, buff=0.8)
        opts.next_to(q, DOWN, buff=0.5)

        self.play(
            FadeIn(opt_a, shift=RIGHT*0.3),
            FadeIn(opt_b, shift=LEFT*0.3),
            run_time=0.9
        )
        self.wait(1.2)

        # Winner highlight
        win_box = SurroundingRectangle(opt_b, color=GREEN,
                                       corner_radius=0.15, stroke_width=2.5)
        win_label = Text("✓ Chosen approach",
                         font="Liberation Sans", font_size=18, color=GREEN)
        win_label.next_to(win_box, DOWN, buff=0.15)
        self.play(Create(win_box), FadeIn(win_label), run_time=0.6)
        self.wait(62.0)  # hold until VO ends

    # ── Reusable components ───────────────────────────────────────────────────

    def _stat_box(self, number: str, label: str, color) -> VGroup:
        num  = Text(number, font="Liberation Sans",
                    font_size=52, color=color, weight=BOLD)
        lab  = Text(label, font="Liberation Sans",
                    font_size=18, color=GREY)
        lab.next_to(num, DOWN, buff=0.1)
        return VGroup(num, lab)

    def _option_box(self, title: str, sub: str, notes: str,
                    color, good: bool) -> VGroup:
        rect  = RoundedRectangle(corner_radius=0.15,
                                  width=3.8, height=2.8,
                                  color=color, fill_opacity=0.07,
                                  stroke_width=1.5)
        t     = Text(title, font="Liberation Sans",
                     font_size=21, color=color, weight=BOLD)
        s     = Text(sub,   font="Liberation Sans",
                     font_size=17, color=GREY)
        n     = Text(notes, font="Liberation Sans",
                     font_size=16, color=WHITE, line_spacing=1.3)
        t.move_to(rect.get_top() + DOWN*0.45)
        s.next_to(t, DOWN, buff=0.22)
        n.next_to(s, DOWN, buff=0.28)
        return VGroup(rect, t, s, n)