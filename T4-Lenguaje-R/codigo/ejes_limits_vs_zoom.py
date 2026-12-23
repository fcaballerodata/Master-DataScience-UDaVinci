"""
UD05 · Ejes en ggplot2 — Lenguaje R (T4)

Réplica en Python (datos INVENTADOS) de la diferencia clave de la unidad:
  - ylim() / scale_y_continuous(limits=)  -> ELIMINA los datos fuera del rango
  - coord_cartesian(ylim=)                -> solo hace ZOOM; no toca los datos
Verifica las cifras del ejemplo y dibuja las tres cajas.

Uso:  python ejes_limits_vs_zoom.py   ->  genera ../img/limits_vs_zoom.png
Requiere: matplotlib, numpy
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)

x = np.array([12, 18, 22, 25, 30, 34, 41, 47, 52, 88, 95], float)   # 11 valores inventados
lim = x[(x >= 0) & (x <= 50)]                                        # lo que deja ylim(0, 50)

def cinco(v):
    q1, q2, q3 = np.percentile(v, [25, 50, 75])
    return q1, q2, q3

print(f"Datos completos (o con zoom): n = {len(x)}, mediana = {np.median(x):.1f}, media = {x.mean():.2f}")
print(f"Con ylim(0, 50):              n = {len(lim)} (se pierden {len(x) - len(lim)}), "
      f"mediana = {np.median(lim):.1f}, media = {lim.mean():.3f}")
print("Q1, mediana, Q3 completos:", [round(float(q), 2) for q in cinco(x)])
print("Q1, mediana, Q3 con ylim: ", [round(float(q), 2) for q in cinco(lim)])

fig, ax = plt.subplots(1, 3, figsize=(10, 3.8), sharey=False)
ax[0].boxplot(x, widths=.5)
ax[0].set_title("Datos completos (n = 11)\nmediana 34,0", fontsize=9)
ax[1].boxplot(lim, widths=.5)
ax[1].set_ylim(0, 100)
ax[1].set_title("ylim(0, 50): quita 3 datos (n = 8)\nmediana 27,5", fontsize=9)
ax[2].boxplot(x, widths=.5)
ax[2].set_ylim(0, 50)
ax[2].set_title("coord_cartesian(ylim = c(0, 50))\nzoom: mediana 34,0 (n = 11)", fontsize=9)
for a in ax:
    a.set_xticks([])
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("Valor (inventado)")
ax[0].set_ylim(0, 100)
fig.suptitle("Limitar el eje con límites elimina datos; con coordenadas solo acerca la vista", fontsize=10)
fig.tight_layout()
fig.savefig(IMG / "limits_vs_zoom.png", dpi=150)
