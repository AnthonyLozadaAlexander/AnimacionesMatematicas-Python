from manim import *

class demo(Scene):
        def construct(self):
            t = Text("Hello World")
            t2 = Text("hello").shift(DOWN)
            self.play(Write(t))
            self.wait(3)
            

class TeoremaPitagoras(Scene):
    def construct(self):
        
        titulo = Text("Teorema De Pitagoras").move_to(UP * 2).scale(1.5)
        # Ecuacion de Pitagoras
        eqn_Pitagoras = MathTex("c^2 = a^2 + b^2", color = YELLOW).scale(1.5)
        despeje = MathTex("c = \\sqrt{a^2 + b^2}", color = YELLOW).scale(1.5)
        
        # Animaciones
        self.play(Write(titulo)) # animar el titulo
        self.play(Write(eqn_Pitagoras)) # animar la ecuacion
        self.play(Transform(eqn_Pitagoras, despeje)) # animar la ecuacion aplicando raiz
        
        # Tiempo de espera para que se vea la animacion
        self.wait(3)

class leccion1(Scene):
    def construct(self):
        