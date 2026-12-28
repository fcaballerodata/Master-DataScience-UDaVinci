"""
UD06 · Elementos gráficos IV — Visualización de Datos (T4)

Con datos INVENTADOS (plataforma de domicilios, solo para ilustrar):
  1. Treemap de dos niveles (categoría > subcategoría): verifica que las áreas
     coinciden con la participación en el total.
  2. Red de 6 clientes (referidos): grado de cada nodo, densidad y camino más corto.
  3. Nube de palabras vs barras por tema con 10 reseñas: muestra que la nube
     fragmenta el concepto "retraso" y que el conteo por tema lo recupera.

Uso:  python elementos_graficos_iv.py   ->  genera ../img/*.png
Requiere: matplotlib, networkx, wordcloud
"""
from collections import Counter
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import networkx as nx
from wordcloud import WordCloud

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)

# ---------- 1. Treemap de dos niveles ----------
ventas = {  # miles de pedidos
    "Restaurantes": {"Comida rápida": 300, "Saludable": 120, "Postres": 80},
    "Mercado": {"Frutas": 90, "Aseo": 60},
    "Farmacia": {"OTC": 50},
}
total = sum(sum(d.values()) for d in ventas.values())
assert total == 700
W, H = 100.0, 60.0
colores = {"Restaurantes": "#4C78A8", "Mercado": "#59A14F", "Farmacia": "#E15759"}

fig, ax = plt.subplots(figsize=(9, 5.4))
x0 = 0.0
for cat, subs in sorted(ventas.items(), key=lambda kv: -sum(kv[1].values())):
    s_cat = sum(subs.values())
    w_cat = W * s_cat / total                      # nivel 1: ancho proporcional
    y0 = 0.0
    for sub, v in sorted(subs.items(), key=lambda kv: -kv[1]):
        h = H * v / s_cat                          # nivel 2: alto proporcional dentro de la categoría
        ax.add_patch(Rectangle((x0, y0), w_cat, h, facecolor=colores[cat],
                               edgecolor="white", linewidth=2, alpha=0.55 + 0.45 * v / s_cat))
        ax.text(x0 + w_cat / 2, y0 + h / 2, f"{sub}\n{100 * v / total:.1f} %",
                ha="center", va="center", fontsize=10, color="white", fontweight="bold")
        area_pct = (w_cat * h) / (W * H)
        print(f"[treemap] {cat} > {sub}: área {area_pct:.1%} (objetivo {100 * v / total:.1f} %)")
        assert abs(area_pct - v / total) < 1e-9
        y0 += h
    ax.text(x0 + 0.8, H + 0.8, f"{cat} ({100 * s_cat / total:.1f} %)", fontsize=10,
            color=colores[cat], fontweight="bold", va="bottom")
    x0 += w_cat
ax.set_xlim(0, W); ax.set_ylim(0, H + 5); ax.axis("off")
ax.set_title("Comida rápida pesa casi la mitad de los pedidos", loc="left", fontsize=13, fontweight="bold", pad=10)
fig.text(0.01, 0.01, "Datos inventados (miles de pedidos, total 700). Área = participación; color = categoría.",
         fontsize=8, color="gray")
fig.savefig(IMG / "treemap_jerarquico.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------- 2. Red de seis clientes ----------
G = nx.Graph([("A", "B"), ("A", "C"), ("A", "D"), ("A", "E"), ("B", "C"), ("E", "F")])
grado = dict(G.degree())
densidad = nx.density(G)
f_d = nx.shortest_path_length(G, "F", "D")
print(f"[red] nodos={G.number_of_nodes()} aristas={G.number_of_edges()}")
print(f"[red] grados={grado}")
print(f"[red] densidad = 2*{G.number_of_edges()}/({G.number_of_nodes()}*{G.number_of_nodes() - 1}) = {densidad:.3f}")
print(f"[red] camino más corto F->D: {f_d} saltos ({nx.shortest_path(G, 'F', 'D')})")
assert grado == {"A": 4, "B": 2, "C": 2, "D": 1, "E": 2, "F": 1}
assert abs(densidad - 0.4) < 1e-9 and f_d == 3

pos = nx.spring_layout(G, seed=7)
fig, ax = plt.subplots(figsize=(6, 4.4))
nx.draw_networkx_edges(G, pos, ax=ax, width=2, edge_color="#9AA5B1")
nx.draw_networkx_nodes(G, pos, ax=ax, node_size=[500 + 450 * grado[n] for n in G],
                       node_color=["#E15759" if n == "A" else "#4C78A8" for n in G])
nx.draw_networkx_labels(G, pos, ax=ax, font_color="white", font_weight="bold")
ax.set_title("A concentra las conexiones de la red", loc="left", fontsize=13, fontweight="bold")
ax.axis("off")
fig.text(0.01, 0.01, f"Datos inventados. Tamaño del nodo = grado (A = 4). Densidad = {densidad:.1f}.",
         fontsize=8, color="gray")
fig.savefig(IMG / "red_clientes.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------- 3. Nube de palabras vs barras por tema ----------
resenas = ["llegó tarde y frío", "demora excesiva pedido frío", "tarde otra vez",
           "el repartidor se demoró mucho", "excelente sabor", "llegó caliente excelente",
           "pedido incompleto", "demora larga", "tarde y sin bebida", "excelente servicio rápido"]
stop = {"y", "el", "se", "otra", "vez", "sin", "mucho", "larga"}
freq = Counter(w for r in resenas for w in r.split() if w not in stop)
print("[nube] palabras más frecuentes:", freq.most_common(6))

temas = {"Retraso": ("tarde", "demor"), "Temperatura": ("frío", "caliente"),
         "Elogio": ("excelente",), "Pedido incompleto": ("incompleto", "sin ")}
conteo = {t: sum(any(k in r for k in ks) for r in resenas) for t, ks in temas.items()}
print("[temas] reseñas por tema (una reseña puede tener varios):", conteo)
assert conteo["Retraso"] == 6 and freq["tarde"] == 3 and freq["excelente"] == 3

fig, axs = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.1, 1]})
wc = WordCloud(width=700, height=420, background_color="white", random_state=3,
               colormap="tab10").generate_from_frequencies(dict(freq))
axs[0].imshow(wc, interpolation="bilinear"); axs[0].axis("off")
axs[0].set_title("Nube: «tarde» y «excelente» parecen empatadas", loc="left", fontsize=11, fontweight="bold")
orden = sorted(conteo.items(), key=lambda kv: kv[1])
axs[1].barh([t for t, _ in orden], [v for _, v in orden], color="#4C78A8")
for i, (_, v) in enumerate(orden):
    axs[1].text(v + 0.1, i, f"{v} de 10", va="center", fontsize=10)
axs[1].set_xlim(0, 7.5); axs[1].set_xlabel("Reseñas que mencionan el tema")
axs[1].spines[["top", "right"]].set_visible(False)
axs[1].set_title("Barras: 6 de 10 reseñas hablan de retraso", loc="left", fontsize=11, fontweight="bold")
fig.text(0.01, 0.01, "Datos inventados (10 reseñas). Una reseña puede tener más de un tema, por eso no suman 10.",
         fontsize=8, color="gray")
fig.savefig(IMG / "nube_vs_barras.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("Figuras guardadas en", IMG)
