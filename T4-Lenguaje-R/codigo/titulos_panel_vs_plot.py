"""
UD06 · Títulos en ggplot2 — réplica en Python (matplotlib), datos INVENTADOS.

Ilustra dos ideas de la unidad con matplotlib, porque R no está disponible en
este entorno (el código R se escribe en titulos_ggplot.R y se corre en RStudio):

  1. Título alineado al PANEL vs alineado a TODO EL GRÁFICO
     (en ggplot2: plot.title.position = "panel" frente a "plot").
     Se mide cuántos píxeles queda el título a la derecha del borde de la figura.
  2. Interlineado de un título de dos líneas
     (en ggplot2: element_text(lineheight = ...)). Se mide la altura del título.

Es una ANALOGÍA: matplotlib no es ggplot2 y no se afirma que los números sean
idénticos a los de R; solo muestra el mecanismo.

Uso:  python titulos_panel_vs_plot.py   ->  genera ../img/titulos_panel_vs_plot.png
Requiere: matplotlib
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)

# Datos inventados: pedidos por zona (miles), con nombres largos a propósito
zonas = ["Centro histórico y corredor financiero", "Norte residencial",
         "Zona industrial del occidente", "Sur universitario"]
pedidos = [48, 35, 22, 40]

DPI = 100
fig, axs = plt.subplots(1, 2, figsize=(12, 3.9), dpi=DPI)
fig.subplots_adjust(left=0.215, right=0.985, top=0.74, bottom=0.14, wspace=1.12)
titulo = "Los pedidos se concentran en el Centro"

for ax in axs:
    ax.barh(zonas, pedidos, color="#4C78A8")
    ax.set_xlabel("Pedidos (miles)")
    ax.spines[["top", "right"]].set_visible(False)

fig.canvas.draw()
r = fig.canvas.get_renderer()
W = fig.get_figwidth() * DPI

def izq_etiquetas_px(ax):
    """Borde izquierdo (px) de la etiqueta de eje más ancha: el borde del 'gráfico completo'."""
    return min(t.get_window_extent(r).x0 for t in ax.get_yticklabels())

# A) Alineado al panel (por defecto en ggplot2): el título nace donde empieza el eje
axs[0].set_title(titulo, loc="left", fontsize=12, fontweight="bold")
x_panel = axs[0].get_position().x0 * W

# B) Alineado a todo el gráfico: el título nace en el borde izquierdo de las etiquetas
x_plot = izq_etiquetas_px(axs[1])
fig.text(x_plot / W, axs[1].get_position().y1 + 0.03, titulo,
         fontsize=12, fontweight="bold", ha="left", va="bottom")

# Rótulos descriptivos de cada panel (arriba del todo)
fig.text(izq_etiquetas_px(axs[0]) / W, 0.97, 'plot.title.position = "panel"', fontsize=9, color="gray", va="top")
fig.text(x_plot / W, 0.97, 'plot.title.position = "plot"', fontsize=9, color="gray", va="top")

borde_etiquetas = izq_etiquetas_px(axs[0])
print(f"[posición] borde izquierdo de las etiquetas largas: {borde_etiquetas:.0f} px")
print(f"[posición] título alineado al panel empieza en {x_panel:.0f} px "
      f"-> {x_panel - borde_etiquetas:.0f} px a la derecha del borde de las etiquetas")
print(f"[posición] título alineado a todo el gráfico: 0 px de diferencia con el borde de sus etiquetas "
      f"(x = {x_plot:.0f} px)")
assert borde_etiquetas >= 0, "las etiquetas se salen de la figura: ampliar el margen izquierdo"

# --- 2. Interlineado ---
fig2, ax2 = plt.subplots(figsize=(4, 2), dpi=DPI)
alturas = {}
for ls in (0.8, 1.2, 1.8):
    t = ax2.text(0, 0, "Ozono y temperatura\nen Nueva York, 1973", fontsize=16, linespacing=ls)
    fig2.canvas.draw()
    alturas[ls] = t.get_window_extent(fig2.canvas.get_renderer()).height
    t.remove()
for ls, h in alturas.items():
    print(f"[interlineado] linespacing={ls}: altura del título de 2 líneas = {h:.0f} px")
plt.close(fig2)

fig.savefig(IMG / "titulos_panel_vs_plot.png", dpi=150)
print("Figura guardada en", IMG / "titulos_panel_vs_plot.png")
