# Manimations

Proyecto de animaciones matemáticas creadas con **Manim Community Edition** y gestionado con `uv`.

## Estructura del proyecto

```text
manimations/
├── escenas/                  # Scripts de escenas de Manim
│   ├── Animaciones.py        # Escenas básicas (HolaMundo, TeoremaPitagoras, FigurasBasicas)
│   ├── Ecuaciones.py         # Fórmulas matemáticas (IdentidadEuler, FormulaCuadratica)
│   └── Lineal.py             # Gráficas de funciones lineales (FuncionLineal)
├── docs/
│   └── sintaxis-manim-ce.md  # Guía rápida de sintaxis de Manim CE
├── media/                    # Videos, imágenes y archivos TeX generados por Manim
├── pyproject.toml            # Configuración y dependencias del proyecto
└── uv.lock                   # Lockfile de dependencias
```

## Cómo ejecutar una escena

```bash
# Vista previa rápida (480p15)
uv run manim -pql escenas/Lineal.py FuncionLineal

# Alta calidad (1080p60)
uv run manim -pqh escenas/Ecuaciones.py FormulaCuadratica
```

Si acabas de clonar el proyecto, instala el entorno virtual con:

```bash
uv sync
```
