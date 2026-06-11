from manim import *

# ─── Global style constants (3B1B-inspired) ───────────────────────────────────
BG      = "#0f0f0f"
ACCENT  = "#58C4DD"   # cyan
GOLD    = "#FFD700"
GREY    = "#888888"
WHITE   = "#EEEEEE"

class S1_Hook(Scene):
    """
    S1 — Hook & Title  (~60s)
    AlphaGo 2016 → câu hỏi lớn: AI có thể hiểu thế giới không?
    """

    def construct(self):
        self.camera.background_color = BG

        # ── 1. OPENING: Year "2016" slams in ─────────────────────────────────
        year = Text("2016", font="Liberation Sans", font_size=120,
                    color=WHITE, weight=BOLD)
        self.play(Write(year), run_time=0.8)
        self.wait(0.4)

        # ── 2. Subtitle under year ────────────────────────────────────────────
        sub = Text("A computer program did something\nthe world thought impossible.",
                   font="Liberation Sans", font_size=28, color=GREY,
                   line_spacing=1.4)
        sub.next_to(year, DOWN, buff=0.5)
        self.play(FadeIn(sub, shift=UP*0.3), run_time=0.9)
        self.wait(1.2)

        # ── 3. AlphaGo label appears ──────────────────────────────────────────
        alphago = Text("AlphaGo", font="Liberation Sans", font_size=52,
                       color=ACCENT, weight=BOLD)
        score   = Text("5 — 0", font="Liberation Sans", font_size=44,
                       color=GOLD)
        label   = Text("vs. Human European Champion",
                       font="Liberation Sans", font_size=24, color=GREY)

        group = VGroup(alphago, score, label).arrange(DOWN, buff=0.3)

        self.play(
            FadeOut(year), FadeOut(sub), run_time=0.6
        )
        self.play(
            FadeIn(alphago, shift=LEFT*0.5),
            run_time=0.6
        )
        self.play(
            FadeIn(score, shift=UP*0.3),
            FadeIn(label, shift=UP*0.2),
            run_time=0.7
        )
        self.wait(1.0)

        # ── 4. Key insight: "Internal model of the game" ──────────────────────
        self.play(FadeOut(group), run_time=0.5)

        insight = Text(
            "It didn't just memorize moves.\nIt built an internal model of the game.",
            font="Liberation Sans", font_size=32, color=WHITE,
            line_spacing=1.5
        )
        self.play(Write(insight, run_time=1.4))
        self.wait(1.5)

        # ── 5. "That idea has been around for decades" ────────────────────────
        old_idea = Text(
            "That idea — an agent with a model of its world\n"
            "— has been around for decades.",
            font="Liberation Sans", font_size=28, color=GREY,
            line_spacing=1.4
        )
        self.play(
            Transform(insight, old_idea), run_time=1.0
        )
        self.wait(1.2)

        # ── 6. "But something has changed." ──────────────────────────────────
        changed = Text("But something has changed.", font="Liberation Sans",
                       font_size=42, color=ACCENT, weight=BOLD)
        self.play(FadeOut(insight), run_time=0.4)
        self.play(Write(changed), run_time=0.9)
        self.wait(0.4)

        dramatically = Text("Dramatically.", font="Liberation Sans",
                            font_size=38, color=GOLD)
        dramatically.next_to(changed, DOWN, buff=0.4)
        self.play(FadeIn(dramatically, shift=DOWN*0.2), run_time=0.6)
        self.wait(1.0)

        # ── 7. Title card ─────────────────────────────────────────────────────
        self.play(FadeOut(changed), FadeOut(dramatically), run_time=0.5)

        title = Text("Scaling World Models for Agents",
                     font="Liberation Sans", font_size=48,
                     color=WHITE, weight=BOLD)
        title.move_to(ORIGIN + UP*0.5)

        byline = Text("CVPR 2025 Tutorial  ·  Sherry Yang",
                      font="Liberation Sans", font_size=22, color=GREY)
        byline.next_to(title, DOWN, buff=0.5)

        underline = Line(
            title.get_left(), title.get_right(),
            color=ACCENT, stroke_width=2
        ).next_to(title, DOWN, buff=0.15)

        self.play(
            FadeIn(title, shift=UP*0.3),
            GrowFromCenter(underline),
            run_time=0.9
        )
        self.play(FadeIn(byline), run_time=0.5)
        self.wait(2.0)

        # ── 8. Teaser line ────────────────────────────────────────────────────
        teaser = Text(
            "How video generation became a simulator for reality itself.",
            font="Liberation Sans", font_size=24, color=GREY,
            line_spacing=1.3
        )
        teaser.next_to(byline, DOWN, buff=0.6)
        self.play(FadeIn(teaser, shift=UP*0.2), run_time=0.7)
        self.wait(14.0)  # hold until VO ends