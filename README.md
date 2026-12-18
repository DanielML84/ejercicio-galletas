# Galletas de la abuela María: control difuso de un horno

Ejercicio del Máster de FP en Inteligencia Artificial y Big Data. Sistema experto con lógica difusa implementado en FuzzyCLIPS.

El índice cromático de las galletas (0 = cruda, 10 = chamuscada) determina la temperatura del horno. Para un índice de 6, el resultado es:

| Método de desdifusificación | Temperatura |
|---|---|
| Media de los máximos | 230 °C |
| Centro de gravedad | 206,25 °C |

El cálculo manual y el de FuzzyCLIPS coinciden.

## Contenido del repositorio

| Archivo o carpeta | Descripción |
|---|---|
| `galletas.clp` | Base de conocimientos: variables difusas y reglas |
| `bh.clp` | Base de hechos: índice cromático = 6 |
| `resolucion_manual.md` | Resolución manual con los cálculos intermedios |
| `graficas.py` y `agregacion.py` | Scripts en Python que generan las gráficas |
| `graficas/` | Funciones de pertenencia de entrada y salida, y agregación |
| `capturas/` | Capturas de la ejecución en FuzzyCLIPS |

## Cómo ejecutarlo en FuzzyCLIPS

Desde la carpeta del repositorio:

    fzclips
    (load "galletas.clp")
    (load "bh.clp")
    (reset)
    (run)
    (maximum-defuzzify 4)
    (moment-defuzzify 4)
    (plot-fuzzy-value t * 150 250 4)

El número 4 es el índice del hecho que contiene la temperatura resultante. Se puede ver con `(facts)`.

## Autor

Daniel Meléndez Loreto