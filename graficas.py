import numpy as np
import matplotlib
matplotlib.use("Agg")  # dibuja a archivo, sin abrir ventana
import matplotlib.pyplot as plt

# Cada conjunto difuso es una lista de puntos (x, grado de pertenencia).
# Son los mismos puntos del enunciado, con la notación μ/x convertida a (x, μ).
ENTRADA = {
    "un poco crudas": [(0, 1), (4, 1), (6, 0.5), (7, 0)],
    "medio hechas":   [(3, 0), (5, 1), (6, 1), (8, 0)],
    "doraditas":      [(5, 0), (7, 1), (10, 1)],
}
SALIDA = {
    "baja":  [(150, 0), (160, 1), (180, 1), (190, 0)],
    "media": [(170, 0), (190, 1), (210, 1), (230, 0)],
    "alta":  [(210, 0), (220, 1), (240, 1), (250, 0)],
}

def dibujar(conjuntos, xmin, xmax, titulo, etiqueta_x, archivo, x_marca=None):
    fig, ax = plt.subplots(figsize=(8, 4))
    for nombre, puntos in conjuntos.items():
        xs = [p[0] for p in puntos]
        ys = [p[1] for p in puntos]
        # Antes del primer punto y después del último, el valor se mantiene.
        xs = [xmin] + xs + [xmax]
        ys = [ys[0]] + ys + [ys[-1]]
        ax.plot(xs, ys, label=nombre, linewidth=2)
    if x_marca is not None:
        ax.axvline(x_marca, color="gray", linestyle="--")
        ax.text(x_marca + 0.05, 1.03, f"x = {x_marca}", color="gray")
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(0, 1.15)
    ax.set_title(titulo)
    ax.set_xlabel(etiqueta_x)
    ax.set_ylabel("Grado de pertenencia")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(archivo, dpi=150)
    plt.close(fig)

dibujar(ENTRADA, 0, 10, "Índice cromático de las galletas",
        "Índice cromático (0 = cruda, 10 = chamuscada)",
        "graficas/entrada_indice_cromatico.png", x_marca=6)
dibujar(SALIDA, 150, 250, "Temperatura del horno",
        "Temperatura (°C)", "graficas/salida_temperatura.png")
print("Gráficas guardadas en la carpeta graficas/")