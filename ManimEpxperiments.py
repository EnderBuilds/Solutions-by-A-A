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
