
from manim import *
import numpy as np

class FuncionLineal(Scene):
    def construct(self) -> None:
        
        plano = Axes(
            x_range=[-5, 5],
            y_range=[-5, 5],
            axis_config= {
             "include_numbers": True, # Incluyo los numeros en los ejes
             "font_size" : 15, # Tamaño de fuente de los numeros en los ejes
              },
            ) # defino el plano cartesiano con un rango de -5 a 5 en ambos ejes
        
        plano.add_coordinates() # agrego las coordenadas al plano cartesiano
        
        recta = plano.plot(lambda x: 4*x + 2, color = RED)
        grupo = VGroup(plano, recta) # Ponemos en grupo el plano y la recta para poder escalarlo
        
        m = 4
        b = 2
        
        raiz = (-b/m)
        
        # Se crea la ecuacion de la funcion lineal en formato latex
        
        equation = MathTex( 
            rf"y = {m}x + {b}",
            rf"\text{{ donde }} m = {m} \text{{ y }} b = {b}",
            r"\text{ Raiz } = \frac{-b}{m}",
            rf"\text{{ Raiz }} = -\frac{{{b}}}{{{m}}} = { raiz }",
            font_size=35,
        ).arrange(DOWN, buff=0.2)
        
        
                
        equation.to_corner(UP + LEFT)
        
        self.play(Create(plano), run_time = 1)
        
        self.play(Create(recta), run_time = 1, rate_func = smooth) # Creamos la recta con una animacion suave
        self.play(grupo.animate.scale(2), run_time = 1.5) # Escalamos el plano y la recta para que se vea mejor
        
        punto = Dot(plano.c2p(0, 2), radius=0.12, color=RED)
        etiqueta = MathTex(r"(0, 2)", font_size=36).next_to(punto, UP)
        
        punto2 = Dot(plano.c2p(0,0), radius = 0.12, color = BLUE)
        etiqueta2 = MathTex(r"(0, 0)", font_size=36).next_to(punto2, DOWN)
        
        punto_Raiz = Dot(plano.c2p(raiz, 0), radius = 0.12, color = YELLOW)
        
        etiqueta_Raiz = MathTex(rf"({{ {raiz} }}, 0)", font_size = 36).next_to(punto_Raiz, UP)
        
        etiqueta.shift(LEFT * 0.5)
        etiqueta2.shift(LEFT * 0.5)
        etiqueta_Raiz.shift(LEFT * 1)
        
        self.play(Write(equation))
        self.play(FadeIn(punto), Write(etiqueta), run_time = 1)
        self.play(FadeIn(punto2), Write(etiqueta2), run_time = 1)
        self.play(FadeIn(punto_Raiz), Write(etiqueta_Raiz), run_time = 1)
        
        
        self.wait(5)
        
        
        