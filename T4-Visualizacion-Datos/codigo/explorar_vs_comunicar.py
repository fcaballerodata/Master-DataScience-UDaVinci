"""
UD02 · Características de la visualización — Visualización de Datos (T4)

Ilustra con datos INVENTADOS (no reales) dos ideas de la unidad:
  1. Explorar vs comunicar: las mismas ventas mensuales por ciudad, primero
     como paneles pequeños para explorar y luego como barras ordenadas con
     un solo mensaje para presentar.
  2. Barras vs pastel: mismas 5 porciones parecidas; en barras la
     comparación se lee de inmediato, en pastel hay que adivinar ángulos.

Uso:  python explorar_vs_comunicar.py   ->  genera ../img/*.png
Requiere: matplotlib, numpy
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)

GRIS, AZUL = "#B0B0B0", "#1F6FB2"

# ---------- datos ilustrativos ----------
rng = np.random.default_rng(7)
meses = np.arange(1, 13)
base = {"Ciudad A": 400, "Ciudad B": 260, "Ciudad C": 180,
        "Ciudad D": 120, "Ciudad E": 90, "Ciudad F": 60}
series = {c: b * (1 + 0.03 * meses) + rng.normal(0, b * 0.05, 12)
          for c, b in base.items()}

# ---------- 1. explorar vs comunicar ----------
fig = plt.figure(figsize=(13, 5))
gs = fig.add_gridspec(2, 6, width_ratios=[1, 1, 1, 0.25, 1.4, 1.4])

# Izquierda: small multiples (explorar)
for i, (ciudad, y) in enumerate(series.items()):
    ax = fig.add_subplot(gs[i // 3, i % 3])
    ax.plot(meses, y, color=AZUL, lw=1.6)
    ax.set_title(ciudad, fontsize=9, loc="left")
    ax.tick_params(labelsize=7)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.text(0.02, 0.96, "EXPLORAR: un panel por ciudad, todo a la vista",
         fontsize=10, weight="bold")

# Derecha: barras ordenadas con un mensaje (comunicar)
ax = fig.add_subplot(gs[:, 4:])
total = {c: y.sum() for c, y in series.items()}
orden = sorted(total, key=total.get)
valores = [total[c] for c in orden]
colores = [AZUL if c == "Ciudad A" else GRIS for c in orden]
ax.barh(orden, valores, color=colores)
for i, v in enumerate(valores):
    ax.text(v + 40, i, f"{v:,.0f}".replace(",", "."), va="center", fontsize=8)
pct = total["Ciudad A"] / sum(total.values()) * 100
ax.set_title(f"COMUNICAR: la Ciudad A concentra el {pct:.0f} % de las ventas",
             fontsize=10, weight="bold", loc="left")
ax.set_xticks([])
for s in ("top", "right", "bottom"):
    ax.spines[s].set_visible(False)
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(IMG / "explorar_vs_comunicar.png", dpi=130)
plt.close(fig)
print("Ciudad A %:", round(pct, 1), "| total:", round(sum(total.values())))

# ---------- 2. barras vs pastel ----------
cats = ["A", "B", "C", "D", "E"]
vals = np.array([24, 22, 21, 19, 14])  # porciones parecidas (ilustrativo)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2))
a1.pie(vals, labels=cats, startangle=90, colors=plt.cm.Set2.colors[:5])
a1.set_title("Pastel: ¿cuál es mayor, A o B?", fontsize=10, loc="left")
o = np.argsort(vals)
a2.barh(np.array(cats)[o], vals[o], color=GRIS)
a2.barh(np.array(cats)[o][-1], vals[o][-1], color=AZUL)
for i, v in enumerate(vals[o]):
    a2.text(v + 0.4, i, f"{v} %", va="center", fontsize=9)
a2.set_title("Barras: se lee de inmediato", fontsize=10, loc="left")
a2.set_xticks([])
for s in ("top", "right", "bottom"):
    a2.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(IMG / "barras_vs_pastel.png", dpi=130)
plt.close(fig)
print("OK: figuras en", IMG)
