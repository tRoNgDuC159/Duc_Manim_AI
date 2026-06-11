from manim import *

class TestScene(Scene):
    def construct(self):
        text = Text("Manim is working!", color=BLUE)
        self.play(Write(text))
        self.wait(1)