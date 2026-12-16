"""
UD04 · Elementos gráficos II — Visualización de Datos (T4)

Con datos INVENTADOS (tiempos de entrega, n = 300, semilla fija):
  1. Histograma con 5, 10 y 30 clases: el número de clases cambia la forma.
     Se imprimen la regla de Sturges y la de Freedman-Diaconis.
  2. Gráfico de bala (Few): medida principal, meta y 3 rangos de fondo.
  3. Aritmética del ejemplo de la guía: rango, amplitud e intervalos.

Uso:  python histograma_y_bala.py   ->  genera ../img/*.png
Requiere: matplotlib, numpy
"""
import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)
AZUL, GRIS = "#1F6FB2", "#B0B0B0"

# ---------- 0. Ejemplo de la guía (300 estudiantes, mín 33, máx 97) ----------
mn, mx, k = 33, 97, 5
rango = mx - mn
amplitud = math.ceil(rango / k)
print(f"Guía: rango = {rango}; amplitud = {rango}/{k} = {rango / k:.1f} -> {amplitud}")
print("Intervalos:", [(mn + amplitud * i, mn + amplitud * i + amplitud - 1) for i in range(k)])

# ---------- 1. Histograma: número de clases ----------
rng = np.random.default_rng(11)
x = np.round(rng.gamma(shape=6, scale=5, size=300) + 10, 1)
n = len(x)
q1, q3 = np.percentile(x, [25, 75])
h_fd = 2 * (q3 - q1) / n ** (1 / 3)
print(f"n = {n}; Sturges = {math.ceil(math.log2(n)) + 1} clases; "
      f"Freedman-Diaconis: ancho {h_fd:.2f} -> {math.ceil((x.max() - x.min()) / h_fd)} clases")
for b in (5, 10, 30):
    c, _ = np.histogram(x, bins=b)
    print(f"{b:>2} clases: {c.tolist()}")

fig, axes = plt.subplots(1, 3, figsize=(10, 3.4), sharey=False)
for ax, b in zip(axes, (5, 10, 30)):
    ax.hist(x, bins=b, color=AZUL, edgecolor="white")
    ax.set_title(f"{b} clases", fontsize=10, loc="left")
    ax.set_xlabel("Minutos")
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Pedidos (inventados)")
fig.suptitle("Mismos datos, distinta historia: el número de clases importa", fontsize=11)
fig.tight_layout()
fig.savefig(IMG / "histograma_clases.png", dpi=150)
plt.close(fig)

# ---------- 2. Gráfico de bala ----------
meta, valor = 90, 78
rangos = [(0, 60, "#9a9a9a"), (60, 85, "#c2c2c2"), (85, 100, "#e3e3e3")]  # malo, aceptable, bueno
fig, ax = plt.subplots(figsize=(6.5, 1.8))
for a, b, c in rangos:
    ax.barh(0, b - a, left=a, height=0.8, color=c, zorder=1)
ax.barh(0, valor, height=0.25, color="#222", zorder=2)
ax.plot([meta, meta], [-0.3, 0.3], color=AZUL, lw=3, zorder=3)
ax.set_yticks([0]); ax.set_yticklabels(["Ventas del mes\n(millones)"])
ax.set_xlim(0, 100)
ax.set_title("Gráfico de bala: valor 78 frente a la meta 90 (datos inventados)",
             fontsize=10, loc="left")
ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig(IMG / "grafico_bala.png", dpi=150)
plt.close(fig)
print("Figuras guardadas en", IMG)
