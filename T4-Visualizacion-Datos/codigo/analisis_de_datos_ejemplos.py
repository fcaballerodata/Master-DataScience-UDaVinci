"""
UD07 · Análisis de datos — Visualización de Datos (T4)

Con datos INVENTADOS (plataforma de domicilios, solo para ilustrar los cuatro
tipos de análisis de la unidad). Verifica todas las cifras del notebook:

  1. Tabla de frecuencias: absoluta, relativa y acumulada (100 pedidos, 4 categorías).
  2. Descriptivo:  total mensual, crecimiento de enero a diciembre.
  3. Diagnóstico:  qué zona explica el crecimiento.
  4. Predictivo:   tendencia lineal y pronóstico (con la advertencia de la extrapolación)
                   y un backtest simple: se ajusta con 9 meses y se compara con los 3 últimos.
  5. Prescriptivo: programación lineal pequeña.

Uso:  python analisis_de_datos_ejemplos.py   ->  genera ../img/analisis_cuatro_tipos.png
Requiere: numpy, scipy, matplotlib
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)

# ---------- 1. Tabla de frecuencias ----------
cat = ["A", "B", "C", "D"]
absoluta = np.array([20, 30, 30, 20])
relativa = absoluta / absoluta.sum()
acumulada = np.cumsum(absoluta)
acum_rel = np.cumsum(relativa)
assert absoluta.sum() == 100 and acumulada[-1] == 100
assert acumulada[1] == 50 and abs(acum_rel[1] - 0.50) < 1e-12

# ---------- 2-4. Serie mensual (miles de pedidos) ----------
centro = np.array([60, 62, 61, 65, 68, 70, 72, 74, 73, 78, 83, 89])
perif = np.array([40, 42, 42, 45, 47, 48, 49, 51, 51, 53, 55, 57])
total = centro + perif
meses = np.arange(1, 13)
assert total.sum() == 1435 and total[0] == 100 and total[-1] == 146
crec = 100 * (total[-1] / total[0] - 1)
d_c, d_p = centro[-1] - centro[0], perif[-1] - perif[0]
aporte_centro = 100 * d_c / (d_c + d_p)
assert (d_c, d_p) == (29, 17) and round(aporte_centro, 1) == 63.0

b1, b0 = np.polyfit(meses, total, 1)
pred = b0 + b1 * meses
r2 = 1 - ((total - pred) ** 2).sum() / ((total - total.mean()) ** 2).sum()
pron = {k: b0 + b1 * k for k in (13, 14, 15)}
assert round(b1, 3) == 3.885 and round(pron[13], 1) == 144.8 and round(r2, 3) == 0.966

# Backtest: ajustar con los primeros 9 meses y predecir 10-12
c1, c0 = np.polyfit(meses[:9], total[:9], 1)
pred_bt = c0 + c1 * meses[9:]
err = total[9:] - pred_bt
mape = 100 * np.mean(np.abs(err) / total[9:])

# ---------- 5. Programación lineal ----------
# max 5x + 4y  s.a. x + y <= 60, 0 <= x <= 40, 0 <= y <= 35
r = linprog([-5, -4], A_ub=[[1, 1]], b_ub=[60], bounds=[(0, 40), (0, 35)])
x_opt, y_opt, valor = r.x[0], r.x[1], -r.fun
assert (round(x_opt), round(y_opt), round(valor)) == (40, 20, 280)

# ---------- Figura 2x2 ----------
AZ, NA, GR, RJ = "#4C78A8", "#F28E2B", "#8A8A8A", "#E15759"
fig, axs = plt.subplots(2, 2, figsize=(11, 7.6))

ax = axs[0, 0]                                           # descriptivo
ax.plot(meses, total, color=AZ, marker="o")
ax.set_title(f"Descriptivo: ¿qué pasó?  +{crec:.0f} % de enero a diciembre", loc="left", fontsize=10)
ax.set_ylabel("Miles de pedidos")

ax = axs[0, 1]                                           # diagnóstico
ax.bar(["Centro", "Periferia"], [d_c, d_p], color=[AZ, GR])
for i, v in enumerate([d_c, d_p]):
    ax.text(i, v + 0.6, f"+{v}", ha="center")
ax.set_title(f"Diagnóstico: ¿por qué?  El centro aporta {aporte_centro:.0f} % del aumento", loc="left", fontsize=10)
ax.set_ylabel("Aumento ene→dic (miles)")
ax.set_ylim(0, 34)

ax = axs[1, 0]                                           # predictivo
ax.plot(meses, total, color=AZ, marker="o", label="Observado")
ax.plot(np.arange(1, 16), b0 + b1 * np.arange(1, 16), color=NA, ls="--", label="Tendencia lineal")
ax.scatter(list(pron), list(pron.values()), color=NA, zorder=3)
ax.axvspan(12.5, 15.5, color=NA, alpha=0.12)
ax.text(12.7, 101, "extrapolación\nsin estacionalidad", fontsize=8)
ax.set_title(f"Predictivo: ¿qué pasará?  Mes 13 ≈ {pron[13]:.0f} mil (R² = {r2:.2f})", loc="left", fontsize=10)
ax.set_xlabel("Mes")
ax.set_ylabel("Miles de pedidos")
ax.legend(frameon=False, loc="upper left")

ax = axs[1, 1]                                           # frecuencias + acumulada
ax.bar(cat, absoluta, color=AZ, label="Absoluta")
ax.set_ylabel("Pedidos (absoluta)")
ax2 = ax.twinx()
ax2.plot(cat, acum_rel * 100, color=RJ, marker="o", label="Acumulada (%)")
ax2.set_ylim(0, 110)
ax2.set_ylabel("Acumulada (%)")
ax.set_title("Sistematización: absoluta y acumulada (A+B = 50 %)", loc="left", fontsize=10)
ax2.spines["top"].set_visible(False)

for a in axs.flat:
    a.spines["top"].set_visible(False)
for a in (axs[0, 0], axs[0, 1], axs[1, 0]):
    a.spines["right"].set_visible(False)
fig.suptitle("Cuatro preguntas, cuatro tipos de análisis (datos inventados)", x=0.01, ha="left",
             fontsize=12, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(IMG / "analisis_cuatro_tipos.png", dpi=150)
plt.close(fig)

# ---------- Resultados ----------
print("Frecuencias:", dict(zip(cat, zip(absoluta.tolist(), relativa.round(2).tolist(), acumulada.tolist()))))
print(f"Suma anual {total.sum()} mil; media {total.mean():.1f} mil/mes; crecimiento ene→dic {crec:.1f} %")
print(f"Aumento centro {d_c}, periferia {d_p}; aporte del centro {aporte_centro:.1f} %")
print(f"Tendencia: {b1:.3f} mil/mes; intercepto {b0:.2f}; R² {r2:.3f}")
print("Pronóstico meses 13-15:", {k: round(v, 1) for k, v in pron.items()})
print(f"Backtest (ajuste con 9 meses): pronóstico meses 10-12 = {pred_bt.round(1).tolist()}, "
      f"real = {total[9:].tolist()}, error absoluto medio % = {mape:.1f}")
print(f"Programación lineal: x = {x_opt:.0f}, y = {y_opt:.0f}, valor = {valor:.0f}")
