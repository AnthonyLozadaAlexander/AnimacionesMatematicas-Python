from turtle import right

from manim import *
import numpy as np

class vector(Scene):
    def construct(self):
        
        # defino el plano cartesiano con un rango de -5 a 5 en ambos ejes
        plano = Axes(
            x_range = [-5, 5],
            y_range = [-5, 5],
            axis_config = {"include_numbers": True, # Incluyo los numeros en los ejes
            "font_size" : 15, # Tamaño de fuente de los numeros en los ejes                                       
        },)
        
        # defino el vector v1 con coordenadas (2, 1) y color amarillo
        v1 = MathTex(r"\vec{v_1} = \begin{pmatrix} 2 \\ 1 \end{pmatrix}", font_size = 38 , color = YELLOW).to_edge(UP)
        
        # defino el vector v2 con coordenadas (-3, 2) y color azul
        v2 = MathTex(r"\vec{v_2} = \begin{pmatrix} -3 \\ 2 \end{pmatrix}", font_size = 38 ,color = BLUE).next_to(v1, DOWN)
        
        v1.to_corner(UP + LEFT)
        v2.to_corner(UP + LEFT)
        v2.shift(DOWN * 1.5)
        
        
        self.play(Write(v1))
        self.play(Write(v2))
        
        self.play(Create(plano))
        
        # defino los vectores en el plano cartesiano con sus respectivas etiquetas
        vector_1 = Arrow(plano.c2p(0,0),plano.c2p(2,1), buff = 0,color = YELLOW)
        etiqueta_1 = MathTex(r"\vec{v_1}", font_size = 36, color = YELLOW).next_to(vector_1.get_end(), UP)
        etiqueta_1.shift(LEFT * 0.5)
        
        vector_2 = Arrow(plano.c2p(0,0), plano.c2p(-3,2), buff = 0,color = BLUE)
        etiqueta_2 = MathTex(r"\vec{v_2}", font_size = 36, color = BLUE).next_to(vector_2.get_end(), UP)    
        etiqueta_2.shift(RIGHT * 0.5)
        
        puntov1 = Dot(plano.c2p(2,1), radius = 0.11, color = WHITE)
        puntov2 = Dot(plano.c2p(-3,2), radius = 0.11, color = WHITE)
        
        etiquetaDotV1 = MathTex(r"\begin{bmatrix} 2 \\ 1 \end{bmatrix}", font_size = 36).next_to(puntov1, UP + RIGHT * 0.5)
        etiquetaDotV2 = MathTex(r"\begin{bmatrix} -3 \\ 2 \end{bmatrix}", font_size = 36).next_to(puntov2, UP + LEFT * 0.5)
        
        # agrego los vectores al plano cartesiano con una animacion de crecimiento
        self.play(GrowArrow(vector_1)) 
        self.play(GrowArrow(vector_2))
        
        # agrego las etiquetas de los vectores al plano cartesiano con una animacion de escritura
        self.play(Write(etiqueta_1))
        self.play(Write(etiqueta_2))
        
        # agrego los puntos de los vectores al plano cartesiano con una animacion de desvanecimiento    
        self.play(FadeIn(puntov1), FadeIn(puntov2))
        
        self.play(Write(etiquetaDotV1), Write(etiquetaDotV2))
        group = VGroup(plano, vector_1, vector_2, etiqueta_1, etiqueta_2, puntov1, puntov2, etiqueta_1, etiqueta_2, etiquetaDotV1, etiquetaDotV2) # Ponemos en grupo el plano y los vectores para poder escalarlo   
         
        # Ponemos en grupo el plano y los vectores para poder escalarlo
        self.play(group.animate.shift(DOWN * 0.4), run_time = 1.5, rate_func = smooth)
        self.play(FadeOut(v1), FadeOut(v2), run_time = 1.5, rate_func = smooth)
        self.play(group.animate.scale(1.5), run_time = 1.5, rate_func = smooth)
        
        destino_2 = Arrow(plano.c2p(2,1), plano.c2p(-1, 3), buff=0, color = BLUE)
        
        self.play(FadeOut(etiqueta_2), FadeOut(puntov2), FadeOut(etiquetaDotV2))
        self.play(Transform(vector_2, destino_2), run_time = 1.5, rate_func = smooth)
        
        self.play(etiqueta_1.animate.shift(UP * 0.5 + RIGHT * 0.8), run_time = 1.5, rate_func = smooth)
        self.wait(1)
        vector_suma = Arrow(plano.c2p(0,0), plano.c2p(-1,3), buff=0, color = WHITE)
        self.play(GrowArrow(vector_suma))
        
        etiqueta_suma = MathTex(r"\vec{v_1} + \vec{v_2} = \begin{bmatrix} -1 \\ 3 \end{bmatrix}", font_size = 40, color = WHITE).next_to(vector_suma.get_end(), UP + LEFT * 0.5)
        
        self.play(Write(etiqueta_suma))
        
        # agrego las etiquetas de los vectores al plano cartesiano con una animacion de escritura
        self.wait(6)