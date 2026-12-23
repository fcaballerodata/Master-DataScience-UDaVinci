"""
UD05 · Elementos gráficos III — Visualización de Datos (T4)

Con datos INVENTADOS (plataforma de domicilios, solo para ilustrar):
  1. Mapa de calor (franja horaria x día) con escala de UN solo tono y leyenda.
  2. Tabla de resaltado (zona x semana) con formato condicional por reglas.
  3. Árbol de probabilidad: verifica que las hojas suman 1 y qué parte de los
     reclamos viene de las entregas tardías.
  4. Treemap (área = ventas, color = margen).
  5. Gráfico de velas (OHLC de 10 días).

Uso:  python elementos_graficos_iii.py   ->  genera ../img/*.png
Requiere: matplotlib, numpy
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import ListedColormap, BoundaryNorm

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)
INK, AZUL, NARANJA = "#14213D", "#1F6F8B", "#C8691B"
AZUL_L, AZUL_XL, NARANJA_L, GRIS = "#A9CBD9", "#DCE8EE", "#F2C79B", "#ECE8DF"

# ---------- 1. Mapa de calor ----------
franjas = [("8–11 h", 120), ("12–14 h", 420), ("15–17 h", 180), ("18–20 h", 380), ("21–23 h", 160)]
dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
factor = [0.90, 0.90, 0.95, 1.00, 1.25, 1.40, 1.30]
M = np.array([[round(b * f) for f in factor] for _, b in franjas])
i, j = np.unravel_index(M.argmax(), M.shape)
print(f"[mapa de calor] pico: {dias[j]} {franjas[i][0]} = {M[i, j]} pedidos")

cmap = ListedColormap([AZUL_XL, AZUL_L, "#4F94B0", "#0E3C52"])
norm = BoundaryNorm([0, 150, 300, 450, 10**6], cmap.N)
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.imshow(M, cmap=cmap, norm=norm, aspect="auto")
ax.set_xticks(range(7), dias)
ax.set_yticks(range(5), [f for f, _ in franjas])
for r in range(5):
    for c in range(7):
        ax.text(c, r, M[r, c], ha="center", va="center", fontsize=8,
                color="white" if M[r, c] >= 300 else INK)
ax.add_patch(Rectangle((j - .5, i - .5), 1, 1, fill=False, ec=NARANJA, lw=3))
ax.set_title("Pedidos promedio por franja y día (datos inventados)", fontsize=10, loc="left")
for s in ax.spines.values():
    s.set_visible(False)
handles = [Rectangle((0, 0), 1, 1, fc=c, ec="none") for c in cmap.colors]
ax.legend(handles, ["< 150", "150–299", "300–449", "≥ 450"], ncol=4, loc="upper center",
          bbox_to_anchor=(0.5, -0.08), frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(IMG / "mapa_calor_pedidos.png", dpi=150)
plt.close(fig)

# ---------- 2. Tabla de resaltado ----------
zonas = {"Norte": [94, 93, 91, 95], "Centro": [88, 86, 83, 84],
         "Sur": [90, 92, 93, 94], "Occidente": [81, 84, 87, 90]}
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.axis("off")
celdas = [[f"{v} %" for v in vs] for vs in zonas.values()]
tabla = ax.table(cellText=celdas, rowLabels=list(zonas), colLabels=["S1", "S2", "S3", "S4"],
                 loc="center", cellLoc="center")
tabla.scale(1, 1.9)
for (r, c), cell in tabla.get_celld().items():
    if r > 0 and c >= 0:
        v = list(zonas.values())[r - 1][c]
        cell.set_facecolor(NARANJA_L if v < 85 else AZUL_L if v >= 92 else GRIS)
    if r == 0:
        cell.set_facecolor(INK)
        cell.get_text().set_color("white")
ax.set_title("Entregas dentro del plazo prometido (datos inventados)\n"
             "naranja < 85 %  ·  gris 85–91 %  ·  azul ≥ 92 %", fontsize=9, loc="left")
fig.tight_layout()
fig.savefig(IMG / "tabla_resaltado.png", dpi=150)
plt.close(fig)
bajo = [(z, f"S{k + 1}") for z, vs in zonas.items() for k, v in enumerate(vs) if v < 85]
print("[tabla de resaltado] celdas bajo 85 %:", bajo)

# ---------- 3. Árbol de probabilidad ----------
p_t, p_l = 0.85, 0.15
rec_t, rec_l = 0.05, 0.40
hojas = {"a tiempo y con reclamo": p_t * rec_t, "a tiempo y sin reclamo": p_t * (1 - rec_t),
         "tarde y con reclamo": p_l * rec_l, "tarde y sin reclamo": p_l * (1 - rec_l)}
for k, v in hojas.items():
    print(f"[árbol] {k}: {v:.4f}")
total_rec = hojas["a tiempo y con reclamo"] + hojas["tarde y con reclamo"]
print(f"[árbol] suma de hojas = {sum(hojas.values()):.4f}; P(reclamo) = {total_rec:.4f}; "
      f"parte de los reclamos que viene de entregas tardías = {hojas['tarde y con reclamo'] / total_rec:.1%}")

# ---------- 4. Treemap (área = ventas, color = margen) ----------
# Rectángulos con el área proporcional a la participación (lienzo 944 x 520)
cats = [("Restaurantes", 46, 14, (0, 0, 434, 520)), ("Supermercado", 24, 6, (434, 0, 340, 347)),
        ("Farmacia", 12, 18, (774, 0, 170, 347)), ("Licores", 8, 22, (434, 347, 227, 173)),
        ("Mascotas", 6, 20, (661, 347, 170, 173)), ("Otros", 4, 10, (831, 347, 113, 173))]
W, H = 944, 520
for n_, s, m, (x, y, w, h) in cats:
    print(f"[treemap] {n_}: área real {w * h / (W * H):.1%} (objetivo {s} %)")
fig, ax = plt.subplots(figsize=(7.2, 4.0))
for n_, s, m, (x, y, w, h) in cats:
    col = NARANJA_L if m < 10 else AZUL_L if m < 18 else "#0E3C52"
    ax.add_patch(Rectangle((x, H - y - h), w, h, fc=col, ec="white", lw=2))
    ax.text(x + 8, H - y - 10, f"{n_}\n{s} % de ventas\nMargen {m} %", va="top", fontsize=7.5,
            color="white" if m >= 18 else INK)
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")
ax.set_title("Ventas (área) y margen (color) por categoría — datos inventados", fontsize=10, loc="left")
fig.tight_layout()
fig.savefig(IMG / "treemap_categorias.png", dpi=150)
plt.close(fig)

# ---------- 5. Gráfico de velas ----------
ohlc = [(100, 104, 99, 103), (103, 106, 102, 105), (105, 107, 101, 102), (102, 103, 97, 98),
        (98, 101, 96, 100), (100, 104, 99, 103), (103, 108, 102, 107), (107, 109, 105, 106),
        (106, 107, 100, 101), (101, 105, 100, 104)]
fig, ax = plt.subplots(figsize=(7.2, 3.8))
for k, (o, h, l, c) in enumerate(ohlc):
    col = AZUL if c >= o else NARANJA
    ax.plot([k, k], [l, h], color=INK, lw=1.5)
    ax.add_patch(Rectangle((k - .3, min(o, c)), .6, max(abs(c - o), .3), fc=col, ec=INK))
ax.set_xticks(range(10), [f"D{k + 1}" for k in range(10)])
ax.set_ylim(94, 111)
ax.set_title("Precio diario de un insumo (índice inventado). Azul: cerró ≥ apertura; naranja: cerró < apertura",
             fontsize=8.5, loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(IMG / "velas_insumo.png", dpi=150)
plt.close(fig)
mn = min(l for _, _, l, _ in ohlc); mx = max(h for _, h, _, _ in ohlc)
print(f"[velas] mínimo {mn} (día {[x[2] for x in ohlc].index(mn) + 1}); máximo {mx} (día {[x[1] for x in ohlc].index(mx) + 1})")
# Vela de la guía: O=100, H=108, L=97, C=106
o, h, l, c = 100, 108, 97, 106
print(f"[vela de ejemplo] cuerpo {o}→{c} (sube), mecha superior hasta {h} ({h - c} sobre el cierre), mecha inferior hasta {l} ({o - l} bajo la apertura)")
