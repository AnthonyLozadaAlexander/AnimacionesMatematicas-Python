from manim import *


# Anima la formula de la identidad de Euler
class IdentidadEuler(Scene):
    def construct(self):
        # define la formula en latex
        formula = MathTex(r"e^{i\pi} + 1 = 0", font_size=72)
        self.play(Write(formula))  # se muestra la formula con el efecto de escritura
        self.wait(1)  # espera de 1 segundo para que se vea la animacion
