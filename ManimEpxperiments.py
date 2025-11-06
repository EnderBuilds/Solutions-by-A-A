from manimlib import *
import numpy as np

class CompletingTheSquare(Scene):
    def construct(self):
        t2c = {
            "a": BLUE,
            "b": RED,
            "c": GREEN,
        }
        
        Equations = VGroup(
            Tex("ax^2 + bx + c = 0", t2c=t2c),
            Tex(R"x^2 + \frac{b}{a}x + \frac{c}{a} = 0", t2c=t2c),
            Tex(R"x^2 + \frac{b}{a}x = -\frac{c}{a}", t2c=t2c),
            Tex(R"x^2 + \frac{b}{a}x + \left(\frac{b}{2a}\right)^2 = \left(\frac{b}{2a}\right)^2 - \frac{c}{a}", t2c=t2c),
            Tex(R"\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}", t2c=t2c),
            Tex(R"x + \frac{b}{2a} = \pm\frac{\sqrt{b^2 - 4ac}}{2a}", t2c=t2c),
            Tex(R"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}", t2c=t2c),
        )
        
        self.play(Write(Equations[0]))
        self.wait(2)
        self.play(TransformMatchingStrings(
                Equations[0], Equations[1], 
                matched_keys=["a", "b", "c"],
                key_map={"+": "-"},
                path_arc=90 * DEG,
                )
            )
        self.wait(2)
        self.play(TransformMatchingStrings(
                Equations[1], Equations[2], 
                matched_keys=["a", "b", "c"],
                key_map={"+": "-"},
                )
            )
        self.wait(2)
        self.play(TransformMatchingStrings(
                Equations[2], Equations[3], 
                matched_keys=["A^2", "B^2", "C^2"],
                key_map={"+": "-"},
                )
            )
        self.wait(2)
        self.play(TransformMatchingStrings(
                Equations[3], Equations[4], 
                matched_keys=["A^2", "B^2", "C^2"],
                key_map={"+": "-"},
                )
            )
        self.wait(2)
        self.play(TransformMatchingStrings(
                Equations[4], Equations[5], 
                matched_keys=["A", "B", "C"],
                key_map={"+": "-"},
                )
            )
        self.wait(2)
        self.play(TransformMatchingStrings(
                Equations[5], Equations[6], 
                matched_keys=["A", "B", "C"],
                key_map={"+": "-"},
                ) 
            )
        self.wait(2)
class MeanValueTheorem(Scene):
    def construct(self):
        Title = Text("Mean Value Theorem", font_size=48)
        self.play(Write(Title))
        self.wait(2)
        self.play(FadeOut(Title))

        t2c = {
            "a" : RED,
            "b" : BLUE,
            "c" : GREEN,
            "x" : PURPLE,
            "z" : TEAL
        }
        theorem = Tex(R"\exists c \in (a,b) | f'(c) = \frac{f(b) - f(a)}{b - a} \iff \forall x, f(x) = \lim_{z\to x} f(z)", font_size=48, t2c=t2c)
        self.play(Write(theorem), run_time=5)
        self.wait(3)
        self.play(FadeOut(theorem))
class CollisionTheory(Scene):
    def construct(self):
        OxygenMolecule = VGroup(
            Circle(radius=0.3, color=RED, fill_opacity=0.5),
            Circle(radius=0.3, color=RED, fill_opacity=0.5),
        ).arrange(RIGHT, buff=0)
        self.add(OxygenMolecule)
        HydrogenMolecule = VGroup(
            Circle(radius=0.2, color=WHITE, fill_opacity=0.5, stroke_color=WHITE),
            Circle(radius=0.2, color=WHITE, fill_opacity=0.5, stroke_color=WHITE),
        ).arrange(RIGHT, buff=0)
        HydrogenMolecule2 = HydrogenMolecule.copy()
        WaterMolecule = VGroup(
            Circle(radius=0.3, color=RED, fill_opacity=0.5),
            Circle(radius=0.2, color=WHITE, fill_opacity=0.5, stroke_color=WHITE).next_to(Circle(radius=0.3, color=RED, fill_opacity=0.5), UP, buff=0),
            Circle(radius=0.2, color=WHITE, fill_opacity=0.5, stroke_color=WHITE).next_to(Circle(radius=0.3, color=RED, fill_opacity=0.5), LEFT, buff=0),
        ).rotate(np.pi / 4)
        self.add(HydrogenMolecule.shift(LEFT * 2 + DOWN * 2), HydrogenMolecule2.shift(RIGHT * 2 + DOWN * 2))
        self.wait(2)
        self.play(HydrogenMolecule.animate.move_to(OxygenMolecule), run_time=3)
        self.play(Transform(VGroup(OxygenMolecule[0], HydrogenMolecule), WaterMolecule.shift(LEFT)), run_time=3)
        self.play(HydrogenMolecule2.animate.move_to(OxygenMolecule[1]), run_time=3)
        WaterMolecule2 = WaterMolecule.copy().rotate(np.pi)
        self.play(Transform(VGroup(OxygenMolecule[1], HydrogenMolecule2), WaterMolecule2.shift(RIGHT * 2)), run_time=3)
        self.wait(2)