# Guía Rápida de Sintaxis — Manim Community Edition (CE)

Referencia práctica de sintaxis para **Manim Community Edition** (`manim >= 0.20`).

---

## 1. Comandos de Terminal (CLI)

Con `uv` (desde la raíz del proyecto):

```bash
# Vista previa rápida en baja calidad (480p15) — ideal mientras programas
uv run manim -pql escenas/Lineal.py FuncionLineal

# Calidad media (720p30)
uv run manim -pqm escenas/Lineal.py FuncionLineal

# Alta calidad (1080p60) — ideal para render final
uv run manim -pqh escenas/Lineal.py FuncionLineal

# 4K (2160p60)
uv run manim -pqk escenas/Lineal.py FuncionLineal

# Solo guardar el último frame como imagen PNG
uv run manim -ps escenas/Lineal.py FuncionLineal

# Exportar como GIF
uv run manim -pql --format=gif escenas/Lineal.py FuncionLineal
```

| Bandera | Significado |
| :--- | :--- |
| `-p` | Reproduce el archivo al terminar (preview) |
| `-q l/m/h/k` | Calidad: `l` (480p15), `m` (720p30), `h` (1080p60), `k` (2160p60) |
| `-s` | Guarda solo el último cuadro como imagen |
| `-a` | Renderiza todas las escenas del archivo |
| `--fps 60` | Define manualmente los fotogramas por segundo |

---

## 2. Estructura Básica de una Escena

```python
from manim import *


class MiEscena(Scene):
    def construct(self):
        texto = Text("Hola Manim CE")
        self.play(Write(texto))
        self.wait(1)
```

Tipos de escena más comunes:
- `Scene`: escena 2D estándar.
- `MovingCameraScene`: permite mover y hacer zoom con la cámara (`self.camera.frame`).
- `ThreeDScene`: escena 3D con cámara orientable.

---

## 3. Texto y Fórmulas Matemáticas (LaTeX)

### Texto normal
```python
titulo = Text("Teorema de Pitágoras", font_size=48, color=YELLOW)
negrita = Text("Importante", weight=BOLD)
```

### Fórmulas con `MathTex` y `Tex`
Usa siempre *raw strings* (`r"..."`) para evitar conflictos con `\` en LaTeX. Si combinas variables de Python, usa `rf"..."` (y dobla las llaves literales `{{` `}}`).

```python
# Fórmula simple
euler = MathTex(r"e^{i\pi} + 1 = 0", font_size=72)

# Fórmula dividida en partes (permite colorear o animar cada parte por índice)
cuadratica = MathTex(
    r"x = \frac{-b \pm \sqrt{",  # índice 0
    r"b^2 - 4ac",                # índice 1
    r"}}{2a}",                   # índice 2
    font_size=56,
)
cuadratica[1].set_color(GREEN)

# Fórmula con variables de Python
m, b = 4, 2
recta_tex = MathTex(rf"y = {m}x + {b}")

# Texto mezclado con matemáticas
enunciado = Tex(r"La raíz es $x = -\frac{b}{m}$")
```

### Llaves y etiquetas (`Brace`)
```python
llave = Brace(cuadratica[1], direction=DOWN, color=YELLOW)
etiqueta = llave.get_tex(r"\Delta")        # LaTeX
etiqueta_txt = llave.get_text("Discriminante")  # Texto normal
```

---

## 4. Figuras Geométricas (Mobjects)

```python
circulo = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
cuadrado = Square(side_length=2, color=YELLOW)
rectangulo = Rectangle(width=4, height=2, color=GREEN)
triangulo = Triangle(color=RED)
poligono = Polygon([-1, -1, 0], [1, -1, 0], [0, 1, 0], color=PURPLE, fill_opacity=0.4)

punto = Dot(point=[1, 2, 0], radius=0.1, color=RED)
linea = Line(start=LEFT * 2, end=RIGHT * 2, color=WHITE)
punteada = DashedLine(ORIGIN, UP * 2)
flecha = Arrow(start=LEFT, end=RIGHT, buff=0)
arco = Arc(radius=1, start_angle=0, angle=PI / 2)
```

---

## 5. Agrupación (`VGroup`)

```python
grupo = VGroup(cuadrado, circulo, triangulo)

# Acomodar elementos en fila o columna
grupo.arrange(RIGHT, buff=0.5)   # Horizontal con separación de 0.5
grupo.arrange(DOWN, buff=0.3)    # Vertical

# Acomodar en cuadrícula
grupo.arrange_in_grid(rows=2, cols=2, buff=0.5)
```

---

## 6. Posicionamiento y Transformaciones Espaciales

### Vectores de dirección
`ORIGIN`, `UP`, `DOWN`, `LEFT`, `RIGHT`, `UL` (arriba-izq), `UR` (arriba-der), `DL` (abajo-izq), `DR` (abajo-der), `IN`, `OUT`.

### Métodos de posición y tamaño
```python
obj.shift(UP * 2 + RIGHT)            # Desplazamiento relativo
obj.move_to([1, -2, 0])              # Posición absoluta
obj.move_to(otro_obj)                # Mueve al centro de otro objeto
obj.next_to(otro_obj, DOWN, buff=0.4)# Coloca al lado de otro objeto
obj.to_edge(UP, buff=0.5)            # Pega a un borde de la pantalla
obj.to_corner(UL)                    # Pega a una esquina (UP + LEFT)
obj.align_to(otro_obj, LEFT)         # Alinea un borde con otro objeto

obj.scale(1.5)                       # Escala 150%
obj.rotate(PI / 4)                   # Rota 45 grados (en radianes)
obj.flip(RIGHT)                      # Voltea horizontalmente
```

---

## 7. Colores y Estilos

```python
# Colores predefinidos: RED, BLUE, GREEN, YELLOW, ORANGE, PURPLE, PINK, TEAL, GOLD, WHITE, GRAY, BLACK
# Variantes de intensidad: BLUE_A (claro) hasta BLUE_E (oscuro)
# También acepta hexadecimal: color="#FF5733"

obj.set_color(BLUE)
obj.set_fill(YELLOW, opacity=0.5)
obj.set_stroke(WHITE, width=4)
obj.set_color_by_gradient(BLUE, GREEN, YELLOW)
```

---

## 8. Animaciones

### Entrada / Creación
| Animación | Uso recomendado |
| :--- | :--- |
| `Create(obj)` | Dibuja el contorno de figuras, líneas y ejes |
| `Write(obj)` | Escribe texto (`Text`) y fórmulas (`MathTex`) |
| `FadeIn(obj, shift=UP)` | Aparición suave (opcionalmente deslizándose) |
| `GrowFromCenter(obj)` | Crece desde su centro |
| `DrawBorderThenFill(obj)` | Dibuja el borde y luego rellena |
| `AddTextLetterByLetter(txt)` | Escribe letra por letra |

### Salida
| Animación | Uso recomendado |
| :--- | :--- |
| `FadeOut(obj, shift=DOWN)` | Desvanece suavemente |
| `Uncreate(obj)` | Deshace el trazado de una figura |
| `Unwrite(obj)` | Borra texto o fórmula |
| `ShrinkToCenter(obj)` | Se encoge hasta desaparecer |

### Transformaciones entre objetos
```python
# Transform: convierte visualmente 'a' en 'b', pero la variable activa sigue siendo 'a'
self.play(Transform(a, b))

# ReplacementTransform: reemplaza 'a' por 'b' en la escena (recomendado en cadenas)
self.play(ReplacementTransform(a, b))

# TransformMatchingTex: anima solo las partes que cambian entre dos fórmulas
eq1 = MathTex("a^2", "+", "b^2", "=", "c^2")
eq2 = MathTex("c^2", "=", "a^2", "+", "b^2")
self.play(TransformMatchingTex(eq1, eq2))
```

### Animar propiedades con `.animate`
```python
self.play(cuadrado.animate.shift(RIGHT * 2).scale(1.5).set_color(RED))
```

### Énfasis
```python
self.play(Indicate(obj, color=YELLOW))     # Resalta brevemente
self.play(Circumscribe(obj, color=RED))    # Encierra con un recuadro/óvalo
self.play(Flash(punto, color=YELLOW))      # Destello radial
self.play(Wiggle(obj))                     # Sacude el objeto
```

### Control de tiempo, ritmo y secuenciación
```python
# Duración y curva de velocidad (rate_func)
# Curvas comunes: smooth, linear, rush_into, rush_from, there_and_back, double_smooth
self.play(Create(circulo), run_time=2, rate_func=smooth)

# Varias animaciones a la vez
self.play(FadeIn(a), Write(b), run_time=1.5)

# Animaciones escalonadas (una tras otra con pequeño retraso)
self.play(LaggedStart(Create(a), Create(b), Create(c), lag_ratio=0.3))

# Animaciones estrictamente secuenciales dentro de un solo play
self.play(Succession(FadeIn(a), a.animate.shift(RIGHT), FadeOut(a)))

# Pausa
self.wait(2)
```

---

## 9. Planos Cartesianos y Gráficas

```python
plano = Axes(
    x_range=[-5, 5, 1],        # [mín, máx, paso]
    y_range=[-5, 5, 1],
    x_length=8,
    y_length=6,
    axis_config={"include_numbers": True, "font_size": 24},
    tips=True,                 # Flechas al final de los ejes
)
etiquetas = plano.get_axis_labels(x_label="x", y_label="f(x)")

# Graficar una función
grafica = plano.plot(lambda x: x**2 - 2, x_range=[-2.5, 2.5], color=BLUE)
etiqueta_grafica = plano.get_graph_label(grafica, label="x^2 - 2")

# Convertir coordenadas matemáticas a posición en pantalla (c2p = coords_to_point)
punto = Dot(plano.c2p(2, 2), color=RED)

# Área bajo la curva y rectángulos de Riemann
area = plano.get_area(grafica, x_range=[0, 2], color=BLUE, opacity=0.3)
riemann = plano.get_riemann_rectangles(grafica, x_range=[0, 2], dx=0.25)

# Línea vertical desde el eje X hasta un punto
linea_v = plano.get_vertical_line(plano.c2p(2, 2), color=YELLOW)
```

---

## 10. Animaciones Dinámicas (`ValueTracker` + `always_redraw`)

Ideal para animar parámetros que cambian continuamente (pendientes, radios, puntos moviéndose sobre una curva):

```python
class TrackerEjemplo(Scene):
    def construct(self):
        plano = Axes(x_range=[-3, 3], y_range=[-1, 9])
        curva = plano.plot(lambda x: x**2, color=BLUE)

        t = ValueTracker(-2)

        punto = always_redraw(
            lambda: Dot(plano.c2p(t.get_value(), t.get_value() ** 2), color=RED)
        )
        etiqueta = always_redraw(
            lambda: DecimalNumber(t.get_value(), num_decimal_places=2).next_to(punto, UP)
        )

        self.add(plano, curva, punto, etiqueta)
        self.play(t.animate.set_value(2), run_time=3, rate_func=smooth)
        self.wait()
```

---

## 11. Escenas 3D (Resumen)

```python
class Escena3D(ThreeDScene):
    def construct(self):
        ejes = ThreeDAxes()
        esfera = Sphere(radius=1, color=BLUE)

        self.set_camera_orientation(phi=70 * DEGREES, theta=-45 * DEGREES)
        self.add(ejes, esfera)
        self.begin_ambient_camera_rotation(rate=0.3)
        self.wait(4)
        self.stop_ambient_camera_rotation()
```

---

## 12. Consejos Rápidos

- **Usa `-pql` mientras pruebas** y cambia a `-pqh` solo para el video final.
- **Prefiere `ReplacementTransform`** sobre `Transform` cuando encadenes varias transformaciones, para que las variables coincidan con lo que está en pantalla.
- **No uses `add_coordinates()` junto con `include_numbers: True`** en `Axes`, porque puede duplicar los números sobre los ejes.
- **Usa `VGroup`** para mover o escalar varios objetos juntos manteniendo sus posiciones relativas.
