# Resolución manual: control difuso del horno

Entrada: índice cromático = 6.

## Fase 1: difusificación

| Conjunto de entrada | Cálculo | Grado μ(6) |
|---|---|---|
| un poco crudas | punto dado en el enunciado: 0.5/6 | 0,5 |
| medio hechas | meseta entre 5 y 6 | 1 |
| doraditas | (6 − 5) / (7 − 5) | 0,5 |

## Fase 2: inferencia

Cada regla tiene una sola condición, así que su grado de activación es el grado de pertenencia de la condición. La temperatura de la conclusión se recorta a ese grado: min(activación, μ).

| Regla | Condición (grado) | Conclusión | Recorte |
|---|---|---|---|
| a) | un poco crudas = 0,5 | temperatura media | media recortada a 0,5 |
| b) | medio hechas = 1 | temperatura alta | alta recortada a 1 (sin cambios) |
| c) | doraditas = 0,5 | temperatura baja | baja recortada a 0,5 |
## Fase 3: agregación

La salida agregada es el máximo, en cada temperatura, de las tres curvas recortadas.

| Tramo (°C) | μ agregada |
|---|---|
| 150 a 155 | (x − 150)/10 |
| 155 a 215 | 0,5 |
| 215 a 220 | (x − 210)/10 |
| 220 a 240 | 1 |
| 240 a 250 | (250 − x)/10 |

![Agregación](graficas/agregacion.png)

## Fase 4: desdifusificación

### Media de los máximos

El máximo de la curva agregada es 1 y se alcanza entre 220 y 240 °C.

T = (220 + 240) / 2 = **230 °C**

### Centro de gravedad

Se divide el área bajo la curva agregada en 6 trozos:

| Trozo | Forma | Área | Centro x | Área × x |
|---|---|---|---|---|
| A: 150 a 155 | triángulo, altura 0,5 | 1,25 | 153,333 | 191,667 |
| B: 155 a 215 | rectángulo, altura 0,5 | 30 | 185 | 5550 |
| C: 215 a 220 (parte baja) | rectángulo, altura 0,5 | 2,5 | 217,5 | 543,75 |
| D: 215 a 220 (parte alta) | triángulo, altura 0,5 | 1,25 | 218,333 | 272,917 |
| E: 220 a 240 | rectángulo, altura 1 | 20 | 230 | 4600 |
| F: 240 a 250 | triángulo, altura 1 | 5 | 243,333 | 1216,667 |
| **Total** | | **60** | | **12375** |

Centroide = 12375 / 60 = **206,25 °C**

## Resultados

| Método | Temperatura |
|---|---|
| Media de los máximos | 230 °C |
| Centro de gravedad | 206,25 °C |