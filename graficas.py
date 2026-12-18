"""Genera las graficas de las funciones de pertenencia del ejercicio
"Galletas de la abuela Maria" y del conjunto de salida agregado para x = 6.

Uso:  python graficas.py   (requiere matplotlib)
Las imagenes se guardan en la carpeta img/.
"""
import os
import numpy as np
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
os.makedirs(OUT, exist_ok=True)

# Conjuntos difusos: listas de puntos (x, mu)
INDICE = {
    "un poco crudas": [(0, 1), (4, 1), (6, 0.5), (7, 0)],
    "medio hechas": [(3, 0), (5, 1), (6, 1), (8, 0)],
    "doraditas": [(5, 0), (7, 1), (10, 1)],
}
TEMPERATURA = {
    "baja": [(150, 0), (160, 1), (180, 1), (190, 0)],
    "media": [(170, 0), (190, 1), (210, 1), (230, 0)],
    "alta": [(210, 0), (220, 1), (240, 1), (250, 0)],
}
COLORES = ["#1f77b4", "#ff7f0e", "#2ca02c"]


def mu(puntos, x):
    """Grado de pertenencia (interpolacion lineal, extremos constantes)."""
    xs, ys = zip(*puntos)
    return np.interp(x, xs, ys)


def dibujar(conjuntos, lo, hi, titulo, xlabel, fichero, marca_x=None):
    x = np.linspace(lo, hi, 2001)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    for (nombre, pts), c in zip(conjuntos.items(), COLORES):
        ax.plot(x, mu(pts, x), color=c, lw=2.2, label=nombre)
        ax.fill_between(x, mu(pts, x), color=c, alpha=0.08)
    if marca_x is not None:
        ax.axvline(marca_x, color="k", ls="--", lw=1)
        for (nombre, pts), c in zip(conjuntos.items(), COLORES):
            v = float(mu(pts, marca_x))
            if v > 0:
                ax.plot(marca_x, v, "o", color=c)
                ax.annotate(f"{v:g}", (marca_x, v), textcoords="offset points",
                            xytext=(6, -12 if v == 1 else 4), color=c)
    ax.set_xlim(lo, hi)
    ax.set_ylim(0, 1.08)
    ax.set_title(titulo)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("grado de pertenencia  $\\mu$")
    ax.grid(alpha=0.3)
    ax.legend(loc="center right")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, fichero), dpi=130)
    plt.close(fig)


# 1) Funciones de pertenencia de entrada y salida
dibujar(INDICE, 0, 10, "Entrada: indice cromatico de las galletas",
        "indice cromatico (0 = cruda, 10 = chamuscada)", "entrada_indice.png")
dibujar(TEMPERATURA, 150, 250, "Salida: temperatura del horno",
        "temperatura (°C)", "salida_temperatura.png")

# 2) Difusificacion para x = 6
dibujar(INDICE, 0, 10, "Difusificacion para indice cromatico = 6",
        "indice cromatico", "difusificacion_x6.png", marca_x=6)

# 3) Inferencia (min) + agregacion (max) + desdifusificacion
x = np.linspace(150, 250, 20001)
grados = {"media": 0.5, "alta": 1.0, "baja": 0.5}   # reglas a), b), c)
recortes = {k: np.minimum(grados[k], mu(TEMPERATURA[k], x)) for k in TEMPERATURA}
agregado = np.maximum.reduce(list(recortes.values()))
cog = np.trapezoid(x * agregado, x) / np.trapezoid(agregado, x)
xmax = x[np.isclose(agregado, agregado.max())]
mom = (xmax.min() + xmax.max()) / 2

fig, ax = plt.subplots(figsize=(9, 4.5))
for (nombre, pts), c in zip(TEMPERATURA.items(), COLORES):
    ax.plot(x, mu(pts, x), color=c, lw=1, ls=":")
    ax.plot(x, recortes[nombre], color=c, lw=1.5,
            label=f"{nombre} recortada a {grados[nombre]:g}")
ax.fill_between(x, agregado, color="grey", alpha=0.35, label="conjunto agregado")
ax.plot(x, agregado, color="k", lw=2)
ax.axvline(mom, color="purple", ls="--", lw=1.5, label=f"MOM = {mom:.2f} °C")
ax.axvline(cog, color="red", ls="--", lw=1.5, label=f"COG = {cog:.2f} °C")
ax.set_xlim(150, 250)
ax.set_ylim(0, 1.08)
ax.set_title("Inferencia (min), agregacion (max) y desdifusificacion para x = 6")
ax.set_xlabel("temperatura (°C)")
ax.set_ylabel("grado de pertenencia  $\\mu$")
ax.grid(alpha=0.3)
ax.legend(loc="upper left", fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "agregacion_desdifusificacion.png"), dpi=130)
plt.close(fig)

print(f"MOM = {mom:.4f}  COG = {cog:.4f}")
