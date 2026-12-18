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

(pendiente)