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

class CommonIonProblem(Scene):
    def construct(self):
        Problem = VGroup(
            TexText("What is the pH of a solution made by adding $0.30$ mol of acetic acid and $0.20$ mol of sodium acetate to enough water to make $1.0$ L of solution?", 
                    font_size=36, t2c={"pH": YELLOW, "acetic acid": BLUE, "sodium acetate": GREEN, "1.0 L": RED}),
            TexText("$K_a$ for acetic acid = $1.8 \cdot 10^{-5}$", font_size=36, t2c={"K_a": RED})
        ).arrange(DOWN, buff=.25)
        self.wait(2)
        self.play(Write(Problem[0]), run_time=6)
        self.wait(2)
        self.play(Write(Problem[1]))
        self.wait(3)
        self.play(Problem.animate.to_edge(UP))
        
        # Create ICE Table
        ice_data = [
            [R"", R"\text{[CH$_3$COOH]}", R"\text{[CH$_3$COO$^-$]}", R"\text{[H$^+$]}"],
            [R"\text{I}", R"=0.30\text{ M}", R"=0.20\text{ M}", R"\approx 0\text{ M}"],
            [R"\text{C}", R"-x", R"+x", R"+x"],
            [R"\text{E}", R"0.30 - x", R"0.20 + x", R"x"]
        ]

        Ice_Table = TexMatrix(
            ice_data,
            v_buff=0.4,
            h_buff=1,
            tex_config={"font_size": 36}
        )
        Ice_Table.shift(LEFT * 0.75)
        # Remove brackets
        Ice_Table.remove(*Ice_Table.get_brackets())
        
        # Add some styling
        Compounds = Ice_Table.get_row(0)
        Compounds[1][1:len(Compounds[1])-1].set_color(BLUE)
        Compounds[2][1:len(Compounds[2])-1].set_color(GREEN)
        Compounds[3][1:len(Compounds[3])-1].set_color(YELLOW)
        ICE = Ice_Table.get_column(0).set_color(BLUE_B)  # First column
        t2c = {
            R"\text{CH}_3\text{COOH}": BLUE,
            R"\text{CH}_3\text{COO}^-": GREEN,
            R"\text{H}^+": YELLOW,
            R"K_a": RED
        }
        
        # Rows for ICE Table
        Initials = Ice_Table.get_row(1)
        Changes = Ice_Table.get_row(2)
        Equilibria = Ice_Table.get_row(3)

        self.play(Write(Compounds), Write(ICE))
        self.wait(2)
        
        
        # Initial Concentrations Calculations
        
        # Calculating Initial Concentration of Acetic Acid
        Initial_Acetic_Acid = Tex(R"[\text{CH}_3\text{COOH}]_i = \frac{0.30\text{ mol}}{1.0\text{ L}} = 0.30\text{ M}", 
                                  font_size=36, t2c=t2c).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(Problem[0].copy(), Initial_Acetic_Acid))
        self.wait(2)
        self.play(TransformMatchingTex(Initial_Acetic_Acid, Initials[1]))
        self.wait(2)
        
        # Calculating Initial Concentration of Acetate Ion
        Disassociation_Sodium_Acetate = Tex(R"\text{NaCH}_3\text{COO} \rightarrow \text{Na}^+ + \text{CH}_3\text{COO}^-",
                                            font_size=36, t2c=t2c).shift(DOWN * 2.5)
        self.play(Write(Disassociation_Sodium_Acetate))
        self.wait(2)
        
        # Converting Moles of Sodium Acetate to Moles of Acetate Ion
        Sodium_Acetate_to_Acetate = Tex(R"0.20\text{ mol }\text{NaCH}_3\text{COO} \cross \frac{1\text{ mol }\text{CH}_3\text{COO}^-}{1\text{ mol }\text{NaCH}_3\text{COO}} = 0.20\text{ mol }\text{CH}_3\text{COO}^-", 
                                        font_size=36, t2c=t2c).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(Disassociation_Sodium_Acetate, Sodium_Acetate_to_Acetate))
        self.wait(2)
        
        # Calculating Initial Concentration of Acetate Ion
        Initial_Acetate_Ion = Tex(R"[\text{CH}_3\text{COO}^-]_i = \frac{0.20\text{ mol}}{1.0\text{ L}} = 0.20\text{ M}", 
                                  font_size=36, t2c=t2c).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(Sodium_Acetate_to_Acetate, Initial_Acetate_Ion))
        self.wait(2)
        self.play(TransformMatchingTex(Initial_Acetate_Ion, Initials[2]))
        self.wait(2)
        
        # Calculating Initial Concentration of Hydrogen Ion
        self.play(Write(Initials[3]))
        self.wait(2)
        
        # Changes Calculations
        
        # Acetic Acid Dissociation
        Acetic_Acid_Dissociation = Tex(R"\text{CH}_3\text{COOH} \rightleftharpoons \text{CH}_3\text{COO}^- + \text{H}^+", 
                                       font_size=36, t2c=t2c).shift(DOWN * 2.5)
        self.play(Write(Acetic_Acid_Dissociation))
        self.wait(2)
        
        # Change in Concentrations
        self.play(Write(Changes[1:]))
        self.wait(2)
        
        # Equilibrium Concentrations Calculations
        self.play(Write(Equilibria[1:]))
        self.wait(2)
        
        # Write Equilibrium Expression
        Equilibrium_Expression = Tex(R"K_a = \frac{[\text{CH}_3\text{COO}^-]_e [\text{H}^+]_e}{[\text{CH}_3\text{COOH}]_e}", 
                                     font_size=36, t2c=t2c).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(Acetic_Acid_Dissociation, Equilibrium_Expression))
        self.wait(2)

        # Substituting Equilibrium Concentrations
        Substituted_Expression = Tex(R"1.8 \cdot 10^{-5} = \frac{(0.20 + x)(x)}{0.30 - x}", 
                                     font_size=36, t2c={R"1.8 \cdot 10^{-5}": RED, R"x": YELLOW, R"0.20 + x": GREEN, R"0.30 - x": BLUE}).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(Equilibrium_Expression, Substituted_Expression,
                                       matched_keys=["K_a", "=", "/"],
                                       key_map={"+": "-", R"\text{CH}_3\text{COOH}": R"0.30 - x", R"\text{CH}_3\text{COO}^-": R"0.20 + x", R"\text{H}^+": "x"},
                                       ))
        self.wait(2)

        # Since x is small, we can approximate the result by ignoring any time we add or subtract x from a number
        x_is_small = Tex(R"1.8 \cdot 10^{-5} \approx \frac{(0.20)(x)}{0.30}", 
                         font_size=36, t2c={R"1.8 \cdot 10^{-5}": RED, R"x": YELLOW, R"0.20": GREEN, R"0.30": BLUE}).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(Substituted_Expression, x_is_small,
                                       matched_keys=["=", "/"],
                                       key_map={"+": "", "-": ""},
                                       ))
        self.wait(2)
        
        # Solve for x
        Solve_for_x = Tex(R"x = \frac{(1.8 \cdot 10^{-5})(0.30)}{0.20} = 2.7 \cdot 10^{-5} \text{ M}", 
                          font_size=36, t2c={R"x": YELLOW, R"2.7 \cdot 10^{-5}": YELLOW, R"0.20": GREEN, R"0.30": BLUE, R"1.8 \cdot 10^{-5}": RED}).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(x_is_small, Solve_for_x,
                                       matched_keys=["x", "="],
                                       key_map={R"1.8 \cdot 10^{-5}": R"(1.8 \cdot 10^{-5})(0.30)", R"0.20": "0.20"},
                                       ))
        self.wait(2)
        
        # [H+] at equilibrium is equal to x
        H_equilibrium = Tex(R"[\text{H}^+]_e = x = 2.7 \cdot 10^{-5} \text{ M}", 
                            font_size=36, t2c={R"\text{H}^+": YELLOW, R"2.7 \cdot 10^{-5}": YELLOW, "x": YELLOW}).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(Solve_for_x, H_equilibrium,
                                       matched_keys=["=", "x"],
                                       key_map={R"[\text{H}^+]_e": R"[\text{H}^+]_e"},
                                       ))
        self.wait(2)
        
        # Calculate pH
        pH_Calculation = Tex(R"\text{pH} = -\log{[\text{H}^+]} = -\log{(2.7 \cdot 10^{-5})} = 4.57", 
                             font_size=36, t2c={"pH": YELLOW, R"\text{H}^+": YELLOW, R"4.57": YELLOW, R"2.7 \cdot 10^{-5}": YELLOW}).shift(DOWN * 2.5)
        self.play(TransformMatchingTex(H_equilibrium, pH_Calculation,
                                       matched_keys=["=", "2.7 \cdot 10^{-5}"],
                                       key_map={R"[\text{H}^+]_e": R"[\text{H}^+]"},
                                       ))
        self.wait(2)
        
        # Final pH Result
        Final_pH = Tex(R"\text{pH} = 4.57", 
                       font_size=48, t2c={"pH": YELLOW, R"4.57": YELLOW}).shift(DOWN * 2.5)
        
        self.play(TransformMatchingTex(pH_Calculation, Final_pH,
                                       matched_keys=["pH", "="],
                                       key_map={R"-\log{[\text{H}^+]}": ""},
                                       ))
        self.wait(1)
        self.play(Final_pH.animate.scale(1.2).center(), FadeOut(Ice_Table), FadeOut(Problem))
        Box = SurroundingRectangle(Final_pH["4.57"]).set_color(YELLOW)
        self.play(ShowCreation(Box))
        self.wait(3)
