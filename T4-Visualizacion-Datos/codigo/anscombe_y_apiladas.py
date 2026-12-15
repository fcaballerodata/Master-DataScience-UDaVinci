"""
UD03 · Elementos gráficos I — Visualización de Datos (T4)

Dos ideas de la unidad:
  1. Cuarteto de Anscombe (1973): cuatro conjuntos con las mismas
     estadísticas de resumen y gráficos muy distintos. Datos publicados
     por Anscombe (también incluidos en R como `anscombe`).
  2. Líneas vs áreas apiladas: con datos INVENTADOS, solo la serie de la
     base de un área apilada se compara bien; en líneas todas se leen.

Uso:  python anscombe_y_apiladas.py   ->  genera ../img/*.png
Requiere: matplotlib, numpy
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)
AZUL, NARANJA, GRIS = "#1F6FB2", "#E07B39", "#B0B0B0"

# ---------- 1. Anscombe ----------
x123 = np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5], float)
x4 = np.array([8] * 10 + [19], float)
y = {
    "I":   (x123, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    "II":  (x123, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    "III": (x123, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    "IV":  (x4,   [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 5.56, 7.91, 6.89, 12.50]),
}

print("Conjunto  n  media_x  media_y  var_y    r      b0     b1     R2")
fig, axes = plt.subplots(2, 2, figsize=(8, 6), sharex=True, sharey=True)
for ax, (nombre, (x, yy)) in zip(axes.ravel(), y.items()):
    yy = np.asarray(yy, float)
    b1, b0 = np.polyfit(x, yy, 1)
    r = np.corrcoef(x, yy)[0, 1]
    print(f"{nombre:<8} {len(x):>2}  {x.mean():6.2f}  {yy.mean():7.2f}  "
          f"{yy.var(ddof=1):6.2f}  {r:6.3f} {b0:6.2f} {b1:6.2f} {r*r:6.3f}")
    ax.scatter(x, yy, color=AZUL, s=28, zorder=3)
    xs = np.array([3, 20])
    ax.plot(xs, b0 + b1 * xs, color=NARANJA, lw=1.6)
    ax.set_title(f"Conjunto {nombre}", fontsize=10, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_xlim(3, 20); ax.set_ylim(2, 14)
fig.suptitle("Misma recta (y = 3,0 + 0,5x), r ≈ 0,82 y R² ≈ 0,67: cuatro realidades distintas",
             fontsize=11)
fig.text(0.5, 0.005, "Fuente: Anscombe (1973).", ha="center", fontsize=8, color="#555")
fig.tight_layout(rect=(0, 0.02, 1, 0.96))
fig.savefig(IMG / "anscombe.png", dpi=150)
plt.close(fig)

# ---------- 2. Líneas vs áreas apiladas (datos inventados) ----------
rng = np.random.default_rng(3)
meses = np.arange(1, 13)
canales = {
    "App":      100 + 4 * meses + rng.normal(0, 3, 12),
    "Web":      70 + 1 * meses + rng.normal(0, 3, 12),
    "Teléfono": 50 - 1.5 * meses + rng.normal(0, 2, 12),
}
cols = [AZUL, NARANJA, GRIS]

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8), sharey=False)
for (n, v), c in zip(canales.items(), cols):
    a1.plot(meses, v, color=c, lw=2, label=n)
a1.set_title("Líneas: cada canal se lee por separado", fontsize=10, loc="left")
a1.legend(frameon=False, fontsize=8)
a2.stackplot(meses, *canales.values(), colors=cols, labels=list(canales))
a2.set_title("Áreas apiladas: solo el de abajo (App) es comparable", fontsize=10, loc="left")
for a in (a1, a2):
    a.spines[["top", "right"]].set_visible(False)
    a.set_xlabel("Mes"); a.set_ylabel("Pedidos (inventados)")
fig.tight_layout()
fig.savefig(IMG / "lineas_vs_areas_apiladas.png", dpi=150)
plt.close(fig)
print("Figuras guardadas en", IMG)
