from manim import *
from manim import animation
import numpy as np


class demo(Scene):
    def construct(self):
        t = Text("Hello World")
        t2 = Text("hello").shift(DOWN)
        self.play(Write(t))
        self.wait(3)


class HolaMundo(Scene):
    def construct(self):
        texto = Text("Hola Mundo")
        self.play(FadeIn(texto))  # efecto de entrada del texto
        self.wait(4)
        self.play(FadeOut(texto))  # efecto de salida del texto
        self.wait(4)
        self.play(Write(texto))  # efecto de salida del texto escrito con write
        self.wait(4)


class TeoremaPitagoras(Scene):
    def construct(self):

        titulo = Text("Teorema De Pitagoras").move_to(UP * 2).scale(1.5)
        # Ecuacion de Pitagoras
        eqn_Pitagoras = MathTex("c^2 = a^2 + b^2", color=YELLOW).scale(1.5)

        despeje = MathTex("c = \\sqrt{a^2 + b^2}", color=YELLOW).scale(1.5)
        eqn_Pitagoras.shift(DOWN * 1)  # mover la ecuacion hacia abajo
        despeje.shift(DOWN * 1)  # mover la ecuacion despejada hacia abajo

        triangulo = Polygon(
            (-1.5, -1.0, 0),
            (1.5, -1.0, 0),
            (-1.5, 1.0, 0),
            color=BLUE,
            fill_opacity=0.25,
        )

        # Animaciones
        self.play(Create(triangulo))
        self.play(Write(titulo))  # animar el titulo

        self.wait(1)  # tiempo de espera para que se vea la animacion

        self.play(FadeOut(titulo))  # animar el titulo desapareciendo

        self.play(
            triangulo.animate.shift(UP * 1)
        )  # animar el triangulo moviendolo hacia arriba
        self.play(Write(eqn_Pitagoras))  # animar la ecuacion

        self.play(
            Transform(eqn_Pitagoras, despeje)
        )  # animar la ecuacion aplicando raiz

        # Tiempo de espera para que se vea la animacion
        self.wait(3)


class FigurasBasicas(Scene):
    def construct(self):
        # Figuras
        # Un cuadrado tiene dos lados
        cuadrado = Square(color=YELLOW)
        # Un Circulo tiene un radio de 1
        circulo = Circle(color=BLUE)

        # Movimiento
        cuadrado.shift(LEFT * 2)  #  dos posiciones a la izquierda
        circulo.shift(RIGHT * 2)  # dos posiciones a la derecha

        # plane = Axes()

        # Animacion
        # self.play(Create(plane)) # animacion de creacion del plano cartesiano
        # self.wait(1)

        self.play(Create(cuadrado))
        self.play(
            Transform(cuadrado, circulo)
        )  # animacion de transformacion del cuadrado a un circulo
        self.wait(1)
