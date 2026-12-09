"""
UD01 · Conceptos generales — Visualización de Datos (T4)

Ilustra dos ideas de Tufte con datos inventados (no reales):
  1. Chartjunk vs gráfico claro: un pastel con 9 categorías y efectos
     frente a barras horizontales ordenadas.
  2. "Decir la verdad": el mismo dato con el eje truncado (exagera la
     diferencia) y con el eje desde cero.

Uso:  python chartjunk_vs_claro.py   ->  genera ../img/*.png
Requiere: matplotlib, numpy
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)

# ---------- 1. chartjunk vs claro ----------
categorias = ["Cat A", "Cat B", "Cat C", "Cat D", "Cat E",
              "Cat F", "Cat G", "Cat H", "Cat I"]
ventas = np.array([22, 19, 17, 13, 10, 8, 5, 4, 2])  # datos ilustrativos

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Izquierda: pastel con 9 porciones, explosión, sombra y colores chillones
ax1.pie(ventas, labels=categorias, explode=[0.08] * 9, shadow=True,
        startangle=40, colors=plt.cm.gist_rainbow(np.linspace(0, 1, 9)),
        autopct="%1.0f%%")
ax1.set_title("Con chartjunk: ¿cuál es mayor, B o A?", fontsize=11)

# Derecha: barras horizontales ordenadas, un solo color, etiquetas directas
orden = np.argsort(ventas)
ax2.barh(np.array(categorias)[orden], ventas[orden], color="#4C6A92")
for y, v in enumerate(ventas[orden]):
    ax2.text(v + 0.3, y, str(v), va="center", fontsize=9)
for lado in ("top", "right", "bottom"):
    ax2.spines[lado].set_visible(False)
ax2.xaxis.set_visible(False)
ax2.set_title("Claro: ordenado, un color, valores a la vista", fontsize=11)

fig.suptitle("Mismos datos, dos comunicaciones (datos inventados)", fontsize=12)
fig.tight_layout()
fig.savefig(IMG / "chartjunk_vs_claro.png", dpi=140)
plt.close(fig)

# ---------- 2. el eje puede mentir ----------
meses = ["Ene", "Feb", "Mar"]
valores = [96, 98, 100]  # variación real de ~4%

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.bar(meses, valores, color="#C0504D")
ax1.set_ylim(95, 101)
ax1.set_title("Eje truncado (95–101): parece un salto enorme")
ax2.bar(meses, valores, color="#4C6A92")
ax2.set_ylim(0, 110)
ax2.set_title("Eje desde cero: la variación real es pequeña")
for ax in (ax1, ax2):
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
fig.tight_layout()
fig.savefig(IMG / "eje_truncado_vs_cero.png", dpi=140)
plt.close(fig)

print("Listo:", sorted(p.name for p in IMG.glob("*.png")))
