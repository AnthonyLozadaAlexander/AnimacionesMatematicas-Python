from pdb import run

from manim import *
import numpy as np

class FuncionLineal(Scene):
    def construct(self) -> None:
        equation = MathTex(
            r"y = 4x + 2", 
            font_size=48
        )
        
        plano = Axes()
        recta = plano.plot(lambda x: 4*x + 2, color = GREEN)
        grupo = VGroup(plano, recta)
        
        self.play(Write(equation))
        self.wait(2)
        self.play(FadeOut(equation))
        
        self.play(Create(plano), run_time = 1)
        
        self.play(Create(recta), run_time = 2, rate_func = smooth)
        self.play(grupo.animate.scale(2), run_time = 1.5)
        
        punto = Dot(plano.c2p(0, 2), radius=0.12, color=RED)
        etiqueta = MathTex(r"(0, 2)", font_size=36).next_to(punto, UP)
        
        punto2 = Dot(plano.c2p(0,0), radius = 0.12, color = BLUE)
        etiqueta2 = MathTex(r"(0, 0)", font_size=36).next_to(punto2, DOWN)
        
        etiqueta.shift(LEFT * 0.5)
        self.play(FadeIn(punto), Write(etiqueta), run_time = 1)
        self.play(FadeIn(punto2), Write(etiqueta2), run_time = 1)
        
        
        self.wait(14)
        
        
        