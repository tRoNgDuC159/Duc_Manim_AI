from manim import *

BG     = "#0f0f0f"
ACCENT = "#58C4DD"
GOLD   = "#FFD700"
GREY   = "#888888"
WHITE  = "#EEEEEE"
GREEN  = "#A8FF78"
RED    = "#FF6B6B"
PURPLE = "#C77DFF"

class S5_Planning(Scene):
    """
    S5 — Using World Models: Planning  (~150s)
    Policy π → generated video → inverse dynamics → robot control
    Long-horizon planning with branching
    """

    def construct(self):
        self.camera.background_color = BG

        self._show_core_problem()
        self._show_old_approach()
        self._show_new_proposal()
        self._show_long_horizon()
        self._show_result()

    # ── Sections ──────────────────────────────────────────────────────────────

    def _show_core_problem(self):
        header = self._section_header("Using World Models: Planning")
        self.play(FadeIn(header), run_time=0.5)

        prob = Text(
            "Problem: map observations to robot control actions.",
            font="Liberation Sans", font_size=26, color=GREY
        )
        prob.next_to(header, DOWN, buff=0.5)
        self.play(FadeIn(prob, shift=UP*0.2), run_time=0.6)

        # Simple flow: obs → policy → action
        flow = self._make_flow(
            ["Observation\n(image)", "Policy  π", "Robot Control\nΔx, Δy"],
            colors=[ACCENT, WHITE, GOLD]
        )
        flow.next_to(prob, DOWN, buff=0.6)
        self.play(FadeIn(flow), run_time=0.9)
        self.wait(1.2)
        self.play(FadeOut(VGroup(header, prob, flow)), run_time=0.5)

    def _show_old_approach(self):
        label = Text("Old approach: one policy per environment, per robot.",
                     font="Liberation Sans", font_size=26, color=RED)
        label.to_edge(UP, buff=0.8)
        self.play(FadeIn(label), run_time=0.5)

        robots = [("π₁", "Robot A", "Δx, Δy",   ACCENT),
                  ("π₂", "Robot B", "Δω, Δα",   GOLD),
                  ("π₃", "Robot C", "Δa, Δb",   GREEN)]

        rows = VGroup()
        for pi, rb, ctrl, color in robots:
            pi_box   = self._box(pi,   2.0, 0.7, color)
            arr1     = Arrow(ORIGIN, RIGHT*0.9, color=GREY,
                             stroke_width=2, tip_length=0.15)
            robot_lbl= Text(rb, font="Liberation Sans",
                            font_size=20, color=color)
            arr2     = Arrow(ORIGIN, RIGHT*0.9, color=GREY,
                             stroke_width=2, tip_length=0.15)
            ctrl_lbl = Text(ctrl, font="Liberation Sans",
                            font_size=20, color=GREY)
            row      = VGroup(pi_box, arr1, robot_lbl,
                              arr2, ctrl_lbl).arrange(RIGHT, buff=0.3)
            rows.add(row)

        rows.arrange(DOWN, buff=0.45)
        rows.next_to(label, DOWN, buff=0.4)
        rows.shift(LEFT*1.5)

        no_share = Text("→  No knowledge sharing",
                        font="Liberation Sans", font_size=22,
                        color=RED, weight=BOLD)
        no_share.next_to(rows, DOWN, buff=0.4)

        self.play(
            LaggedStart(*[FadeIn(r, shift=DOWN*0.15) for r in rows],
                        lag_ratio=0.25),
            run_time=1.0
        )
        self.play(FadeIn(no_share, shift=LEFT*0.2), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(VGroup(label, rows, no_share)), run_time=0.5)

    def _show_new_proposal(self):
        header = Text("Proposal: text-to-video as a universal policy.",
                      font="Liberation Sans", font_size=28,
                      color=ACCENT, weight=BOLD)
        header.to_edge(UP, buff=0.8)
        self.play(FadeIn(header), run_time=0.5)

        # Full pipeline
        nodes = [
            ("Observation", ACCENT),
            ("Policy  π", WHITE),
            ("Generated\nVideo", GOLD),
            ("Inverse\nDynamics\nf(·|x)", PURPLE),
            ("Robot\nControl\nΔx, Δy", GREEN),
        ]
        flow = self._make_flow(
            [n[0] for n in nodes],
            colors=[n[1] for n in nodes],
            node_w=2.0, node_h=1.1, font_size=18
        )
        flow.next_to(header, DOWN, buff=0.6)
        self.play(FadeIn(flow), run_time=1.2)

        key = Text(
            "One policy. All robots. All environments.\n"
            "Each robot uses its own inverse dynamics model.",
            font="Liberation Sans", font_size=22,
            color=WHITE, line_spacing=1.4
        )
        key.next_to(flow, DOWN, buff=0.5)
        self.play(FadeIn(key, shift=UP*0.2), run_time=0.7)
        self.wait(1.8)
        self.play(FadeOut(VGroup(header, flow, key)), run_time=0.5)

    def _show_long_horizon(self):
        header = Text("Long-Horizon Planning",
                      font="Liberation Sans", font_size=34,
                      color=WHITE, weight=BOLD)
        header.to_edge(UP, buff=0.8)
        self.play(FadeIn(header), run_time=0.5)

        challenge = Text(
            'Challenge: "Put the fruits into the top drawer"',
            font="Liberation Sans", font_size=24, color=GREY
        )
        challenge.next_to(header, DOWN, buff=0.4)
        self.play(FadeIn(challenge), run_time=0.5)

        steps_data = [
            ("Action 1", "Open top drawer",           ACCENT),
            ("Action 2", "Place banana in drawer",    GOLD),
            ("Action 3", "Place apple in drawer",     GREEN),
            ("Action 4", "Close top drawer",          PURPLE),
        ]

        steps = VGroup()
        for i, (act, desc, color) in enumerate(steps_data):
            act_lbl  = Text(act,  font="Liberation Sans",
                            font_size=16, color=color, weight=BOLD)
            desc_lbl = Text(desc, font="Liberation Sans",
                            font_size=16, color=GREY)
            box = RoundedRectangle(corner_radius=0.1, width=2.8, height=0.9,
                                   color=color, fill_opacity=0.08, stroke_width=1.2)
            act_lbl.move_to(box.get_center() + UP*0.18)
            desc_lbl.move_to(box.get_center() + DOWN*0.18)
            steps.add(VGroup(box, act_lbl, desc_lbl))

        arrows_h = VGroup(*[
            Arrow(ORIGIN, RIGHT*0.4, color=GREY,
                  stroke_width=1.8, tip_length=0.13)
            for _ in range(3)
        ])

        row = VGroup()
        for i, step in enumerate(steps):
            row.add(step)
            if i < len(steps) - 1:
                row.add(arrows_h[i])
        row.arrange(RIGHT, buff=0.15)
        row.next_to(challenge, DOWN, buff=0.6)

        self.play(
            LaggedStart(*[FadeIn(s, shift=DOWN*0.1)
                          for s in row if isinstance(s, VGroup)],
                        lag_ratio=0.2),
            run_time=1.0
        )

        branch_note = Text(
            "Plan in video + language space simultaneously.\n"
            "Branch, evaluate, keep best paths.",
            font="Liberation Sans", font_size=20,
            color=ACCENT, line_spacing=1.3
        )
        branch_note.next_to(row, DOWN, buff=0.5)
        self.play(FadeIn(branch_note, shift=UP*0.2), run_time=0.6)
        self.wait(1.5)
        self.play(FadeOut(VGroup(header, challenge, row, branch_note)),
                  run_time=0.5)

    def _show_result(self):
        stat = VGroup(
            Text("56%", font="Liberation Sans", font_size=80,
                 color=GOLD, weight=BOLD),
            Text("task performance",
                 font="Liberation Sans", font_size=26, color=GREY),
            Text("with 2 language branches × 4 video branches",
                 font="Liberation Sans", font_size=20, color=GREY),
        ).arrange(DOWN, buff=0.25)

        self.play(
            FadeIn(stat[0], shift=UP*0.3),
            run_time=0.7
        )
        self.play(FadeIn(stat[1]), FadeIn(stat[2]), run_time=0.5)
        self.wait(76.0)  # hold until VO ends

    # ── Utilities ─────────────────────────────────────────────────────────────

    def _section_header(self, text: str) -> VGroup:
        t    = Text(text, font="Liberation Sans",
                    font_size=32, color=WHITE, weight=BOLD)
        line = Line(LEFT*5, RIGHT*5, color=ACCENT, stroke_width=1.5)
        line.next_to(t, DOWN, buff=0.12)
        return VGroup(t, line).to_edge(UP, buff=0.5)

    def _box(self, label: str, w=2.2, h=0.75, color=ACCENT) -> VGroup:
        rect = RoundedRectangle(corner_radius=0.12, width=w, height=h,
                                color=color, fill_opacity=0.1, stroke_width=1.5)
        text = Text(label, font="Liberation Sans",
                    font_size=22, color=color)
        text.move_to(rect.get_center())
        return VGroup(rect, text)

    def _make_flow(self, labels, colors, node_w=2.2, node_h=0.85,
                   font_size=20) -> VGroup:
        nodes = VGroup()
        for lbl, col in zip(labels, colors):
            rect = RoundedRectangle(corner_radius=0.12,
                                    width=node_w, height=node_h,
                                    color=col, fill_opacity=0.1,
                                    stroke_width=1.5)
            text = Text(lbl, font="Liberation Sans",
                        font_size=font_size, color=col, line_spacing=1.2)
            text.move_to(rect.get_center())
            nodes.add(VGroup(rect, text))

        arrows = VGroup(*[
            Arrow(ORIGIN, RIGHT*0.5, color=GREY,
                  stroke_width=2, tip_length=0.15)
            for _ in range(len(labels) - 1)
        ])

        full = VGroup()
        for i, node in enumerate(nodes):
            full.add(node)
            if i < len(nodes) - 1:
                full.add(arrows[i])
        full.arrange(RIGHT, buff=0.2)
        return full