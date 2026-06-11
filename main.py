"""
main.py — render all scenes individually
Usage:
    manim -pql main.py S1_Hook
    manim -pql main.py S2_ProblemSetup
    manim -pql main.py S3_BigShift
    manim -pql main.py S4_Building
    manim -pql main.py S5_Planning
    manim -pql main.py S6_Evaluating
    manim -pql main.py S7_Improving
    manim -pql main.py S8_Closing

Render all at once (final quality):
    for cls in S1_Hook S2_ProblemSetup S3_BigShift S4_Building \
               S5_Planning S6_Evaluating S7_Improving S8_Closing; do
        manim -qh main.py $cls
    done
"""

from scenes.s1_hook    import S1_Hook
from scenes.s2_problem import S2_ProblemSetup
from scenes.s3_shift   import S3_BigShift
from scenes.s4_building import S4_Building
from scenes.s5_planning import S5_Planning
from scenes.s6_s7_s8   import S6_Evaluating, S7_Improving, S8_Closing

__all__ = [
    "S1_Hook",
    "S2_ProblemSetup",
    "S3_BigShift",
    "S4_Building",
    "S5_Planning",
    "S6_Evaluating",
    "S7_Improving",
    "S8_Closing",
]
