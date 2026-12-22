from manim import *


# Anima la formula de la identidad de Euler
class IdentidadEuler(Scene): 
    def construct(self):
        # define la formula en latex
        formula = MathTex(r"e^{i\pi} + 1 = 0", font_size=72)
        self.play(Write(formula))  # se muestra la formula con el efecto de escritura
        self.wait(1)  # espera de 1 segundo para que se vea la animacion


# Anima la ecuacion cuadratica
class FormulaCuadratica(Scene):
    def construct(self) -> None:

        # r"" permite que los caracteres especiales de latex se interpreten correctamente

        # \ permite que la ecuacion se divida en varias lineas para que se vea mejor

        equation = MathTex(
            r"x = \frac{-b \pm \sqrt{",
            r"b^2 - 4ac", 
            r"}}{2a}", 
            font_size=48
        )

        # al discriminante se le cambia el color a magenta para que resalte mas
        equation[1].set_color(PURE_GREEN)

        # se crea una llave para resaltar el discriminante y se le agrega una etiqueta con el simbolo delta
        llave = Brace(equation[1], direction=DOWN, color=YELLOW)

        # tomamos la llave y le asignamos una etiqueta con el simbolo delta en color amarillo
        etiqueta = llave.get_tex(r"\Delta")
        etiqueta.set_color(YELLOW)

        # escribimos la ecuacion
        self.play(Write(equation))
        self.play(GrowFromCenter(llave), FadeIn(etiqueta))

        self.wait(2)
