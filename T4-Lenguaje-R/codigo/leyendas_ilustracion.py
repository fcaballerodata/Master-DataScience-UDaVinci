"""
UD07 · Leyendas en ggplot2 — réplica en Python (matplotlib), datos INVENTADOS.

R no está disponible en este entorno (el código R está en leyendas_ggplot.R y se
corre en RStudio). Este script ilustra con matplotlib tres ideas de la unidad y
VERIFICA las cifras que se citan en el notebook:

  1. Leyenda dentro del panel: cuántos puntos tapa según dónde se ponga
     (en ggplot2: legend.position = "inside" + legend.position.inside).
  2. Tamaño de los símbolos de la leyenda (en ggplot2: guide_legend(override.aes
     = list(size = 6))): se lee el tamaño del marcador antes y después.
  3. Leyenda manual con una línea y un punto (en ggplot2: scale_color_manual() +
     override.aes con linetype = c(1, 0) y shape = c(NA, 16)).
  4. Etiquetas por posición después de reordenar los niveles (imprecisión de la
     guía): se comprueba qué etiqueta le toca a cada estación.

Es una ANALOGÍA: matplotlib no es ggplot2; solo muestra el mecanismo.

Uso:  python leyendas_ilustracion.py   ->  genera ../img/leyendas_ilustracion.png
Requiere: numpy, matplotlib
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)

# ---------- Datos inventados: temperatura diaria de 2 años, por estación ----------
rng = np.random.default_rng(7)
dias = np.arange(0, 730, 5)                       # 146 observaciones
mes = (dias % 365) // 30.42                       # 0..11
temp = 14 + 11 * np.sin(2 * np.pi * (dias - 100) / 365) + rng.normal(0, 2.0, dias.size)


def estacion(m):
    m = int(m) + 1
    if m in (12, 1, 2):
        return "Winter"
    if m in (3, 4, 5):
        return "Spring"
    if m in (6, 7, 8):
        return "Summer"
    return "Autumn"


est = np.array([estacion(m) for m in mes])
orden = ["Winter", "Spring", "Summer", "Autumn"]          # tras el relevel de la sección 8
col = {"Winter": "#4C78A8", "Spring": "#59A14F", "Summer": "#E15759", "Autumn": "#F28E2B"}
assert est.size == 146 and set(est) == set(orden)


def dibujar(ax, s=14):
    for e in orden:
        k = est == e
        ax.scatter(dias[k], temp[k], s=s, color=col[e], label=e, zorder=2)
    ax.set_xlabel("Día")
    ax.set_ylabel("Temperatura (°C)")


fig, axs = plt.subplots(2, 2, figsize=(11, 7.4))

# ---------- A. Leyenda arriba, horizontal (position = "top", direction horizontal) ----------
ax = axs[0, 0]
dibujar(ax)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=4, frameon=False, title=None)
ax.set_title("A. Fuera del panel, arriba (horizontal)", loc="left", fontsize=10, pad=26)

# ---------- B. Leyenda dentro: cuántos puntos tapa (se mide tras fijar el layout) ----------
axB = axs[0, 1]
dibujar(axB)

# ---------- C. Tamaño de los símbolos de la leyenda (override.aes) ----------
ax = axs[1, 0]
dibujar(ax)
leg_c = ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False)
tam_antes = leg_c.legend_handles[0].get_sizes()[0]            # área en puntos^2
for h in leg_c.legend_handles:
    h.set_sizes([14 * 6])
tam_despues = leg_c.legend_handles[0].get_sizes()[0]
ax.set_title("C. Símbolos de la leyenda más grandes", loc="left", fontsize=10)

# ---------- D. Leyenda manual: una línea gris y un punto naranja ----------
ax = axs[1, 1]
ozono = 30 + 10 * np.sin(np.arange(31) / 4) + rng.normal(0, 4, 31)
ax.plot(np.arange(1, 32), ozono, color="gray", lw=1.5, zorder=1)
ax.scatter(np.arange(1, 32), ozono, color="darkorange", s=16, zorder=2)
ax.set_xlabel("Día")
ax.set_ylabel("Ozono (ppb)")
h_linea = Line2D([], [], color="gray", lw=1.5, marker=None, ls="-", label="línea")
h_punto = Line2D([], [], color="darkorange", marker="o", ls="", markersize=5, label="puntos")
ax.legend(handles=[h_linea, h_punto], loc="upper right", frameon=False)
assert h_linea.get_marker() in ("None", None, "") and h_punto.get_linestyle() in ("None", "", " ")
ax.set_title("D. Leyenda manual: una línea y un punto", loc="left", fontsize=10)

for a in axs.flat:
    a.spines[["top", "right"]].set_visible(False)

fig.suptitle("Leyendas: posición, símbolos y leyenda manual (datos inventados)", x=0.01, ha="left",
             fontsize=12, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.canvas.draw()                       # el layout ya está fijo: ahora sí se pueden medir las cajas


def tapados(leg):
    """Cuenta los puntos que quedan bajo la caja de la leyenda (coordenadas de pantalla)."""
    caja = leg.get_window_extent(fig.canvas.get_renderer())
    px = axB.transData.transform(np.column_stack([dias, temp]))
    return int(np.sum([caja.contains(x, y) for x, y in px]))


esquinas = {"abajo-izquierda": "lower left", "abajo-derecha": "lower right",
            "arriba-izquierda": "upper left", "arriba-derecha": "upper right"}
conteo = {}
for nombre, loc in esquinas.items():
    leg = axB.legend(loc=loc, bbox_to_anchor=None, frameon=True, framealpha=1.0, borderaxespad=0.4)
    fig.canvas.draw()
    conteo[nombre] = tapados(leg)
peor = max(conteo, key=conteo.get)
mejor = min(conteo, key=conteo.get)
n_bajo, n_alto = conteo[peor], conteo[mejor]
# Se deja visible la peor esquina, con fondo transparente (como en la guía)
axB.legend(loc=esquinas[peor], frameon=True, framealpha=0.0, borderaxespad=0.4)
axB.set_title(f"B. Dentro: {peor} tapa {n_bajo} puntos; {mejor}, {n_alto}",
              loc="left", fontsize=10)
fig.savefig(IMG / "leyendas_ilustracion.png", dpi=150)
plt.close(fig)

# ---------- 4. Etiquetas por posición tras reordenar los niveles ----------
etiquetas_guia = ["Mar—May", "Jun—Aug", "Sep—Nov", "Dec—Feb"]    # en el orden del ejemplo de la guía
por_posicion = dict(zip(orden, etiquetas_guia))                    # niveles: Winter, Spring, Summer, Autumn
correctas = {"Winter": "Dec—Feb", "Spring": "Mar—May", "Summer": "Jun—Aug", "Autumn": "Sep—Nov"}
mal = [e for e in orden if por_posicion[e] != correctas[e]]

print(f"Observaciones: {est.size}; por estación: " +
      ", ".join(f"{e}={int((est == e).sum())}" for e in orden))
print("Puntos bajo la leyenda según la esquina: " + ", ".join(f"{k}={v}" for k, v in conteo.items()))
assert n_bajo > n_alto
print(f"Área del símbolo en la leyenda (pt²): antes {tam_antes:.0f}, después {tam_despues:.0f} "
      f"(x{tam_despues / tam_antes:.1f})")
print("Etiquetas por posición tras el relevel:",
      ", ".join(f"{e}→{por_posicion[e]}" for e in orden))
print(f"Estaciones mal rotuladas si se asigna por posición: {len(mal)} de 4 -> {mal}")
assert tam_despues > tam_antes
assert len(mal) == 4
