"""
UD03 · Análisis de los datos — Lenguaje R (T4)

Réplica en Python (networkx) de la red de juguete del notebook UD03, para
VERIFICAR las cifras que luego se obtienen en R con igraph y para dibujar
la red coloreada por comunidad. Red inventada: 8 nodos, 11 aristas, dos
grupos de 4 unidos por el puente 4-5.

Uso:  python red_toy_comunidades.py   ->  ../img/red_comunidades.png
Requiere: networkx, matplotlib
"""
from pathlib import Path
import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from networkx.algorithms.community import girvan_newman, modularity

IMG = Path(__file__).resolve().parent.parent / "img"
IMG.mkdir(exist_ok=True)

aristas = [(1,2),(1,3),(2,3),(2,4),(3,4),(5,6),(5,7),(6,7),(6,8),(7,8),(4,5)]
g = nx.Graph(aristas)

print("aristas:", g.number_of_edges())
print("grados:", [d for _, d in sorted(g.degree())])
print("transitividad global:", round(nx.transitivity(g), 4))
print("transitividad local:", [round(v, 2) for _, v in sorted(nx.clustering(g).items())])
print("distancia media:", round(nx.average_shortest_path_length(g), 4))
print("diametro:", nx.diameter(g), "| densidad:", round(nx.density(g), 4))

eb = nx.edge_betweenness_centrality(g, normalized=False)
print("intermediacion de aristas (puente 4-5):", eb[(4, 5)])

comunidades = next(girvan_newman(g))          # primer corte de Girvan-Newman
grupos = [sorted(c) for c in comunidades]
print("comunidades:", grupos)
print("Q (2 grupos):", round(modularity(g, comunidades), 4))

# ---------- figura ----------
color = {n: ("#1F6FB2" if n in grupos[0] else "#E07B39") for n in g}
pos = nx.spring_layout(g, seed=1)
fig, ax = plt.subplots(figsize=(5.5, 4))
nx.draw_networkx_edges(g, pos, ax=ax, edge_color="#999", width=1.4)
nx.draw_networkx_nodes(g, pos, ax=ax, node_color=[color[n] for n in g],
                       node_size=[250 + 150 * g.degree(n) for n in g])
nx.draw_networkx_labels(g, pos, ax=ax, font_color="white", font_size=9)
ax.set_title("Dos comunidades unidas por un puente (4-5)\ncolor = comunidad, tamaño = grado",
             fontsize=10, loc="left")
ax.axis("off")
fig.tight_layout()
fig.savefig(IMG / "red_comunidades.png", dpi=150)
print("Figura guardada en", IMG)
