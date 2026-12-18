import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def trapecio(x, puntos):
    xs = [p[0] for p in puntos]
    ys = [p[1] for p in puntos]
    return np.interp(x, xs, ys)

x = np.linspace(150, 250, 1001)
baja = trapecio(x, [(150, 0), (160, 1), (180, 1), (190, 0)])
media = trapecio(x, [(170, 0), (190, 1), (210, 1), (230, 0)])
alta = trapecio(x, [(210, 0), (220, 1), (240, 1), (250, 0)])

# Fase 2: recorte de cada conjunto de salida con el grado de su regla.
baja_rec = np.minimum(baja, 0.5)
media_rec = np.minimum(media, 0.5)
alta_rec = np.minimum(alta, 1.0)

# Fase 3: agregación = máximo de las tres curvas recortadas.
agregada = np.maximum.reduce([baja_rec, media_rec, alta_rec])

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, baja_rec, "--", label="baja recortada (0,5)")
ax.plot(x, media_rec, "--", label="media recortada (0,5)")
ax.plot(x, alta_rec, "--", label="alta recortada (1)")
ax.fill_between(x, agregada, alpha=0.3, color="gray", label="agregación (máximo)")
ax.plot(x, agregada, color="black", linewidth=2)
ax.set_xlim(150, 250)
ax.set_ylim(0, 1.15)
ax.set_title("Agregación de las reglas (índice cromático = 6)")
ax.set_xlabel("Temperatura (°C)")
ax.set_ylabel("Grado de pertenencia")
ax.grid(True, alpha=0.3)
ax.legend(loc="lower center")
fig.tight_layout()
fig.savefig("graficas/agregacion.png", dpi=150)
print("Gráfica guardada en graficas/agregacion.png")