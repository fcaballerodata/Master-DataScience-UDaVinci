# UD03 · Análisis de los datos — Descubrimiento de Conocimiento con Lenguaje R (T4)

> **Fuente:** guía académica "Unidad 3 – Análisis de los datos" (LMS UDaVinci). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son del curso, no de la unidad). El texto del PDF se extrajo con partes mezcladas; lo que no se leyó con claridad está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en 4 bloques, con preguntas de comprensión (resumen en la sección 10). Semana 3: sin foro ni actividad práctica.
> **Sobre el código:** R **no está disponible en mi entorno de trabajo**, así que el código R **no se ejecutó**: córrelo en RStudio. Las cifras de los ejemplos (tendencia de pedidos y red de juguete) se verificaron replicando el cálculo en Python (numpy, scipy, networkx); ver `codigo/red_toy_comunidades.py`.
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.
> **Ejemplo propio:** la guía trae un grafo de 10 nodos cuya matriz no se pudo leer en el PDF (la extracción la mezcla), por eso sus resultados no se pueden reproducir. Construí una **red de juguete propia** (8 nodos) con cifras verificadas.

---

## 1. Resumen ejecutivo

- **BI vs Business Analytics:** la *Business Intelligence* **informa** sobre lo ocurrido (reactiva); la *Business Analytics* **predice** y recomienda (proactiva).
- **Proceso:** KDD (Fayyad et al., 1996) y CRISP-DM (Wirth y Hipp, 2000, seis fases) ordenan el trabajo de análisis.
- **Grafos:** una red se representa con **nodos** (vértices) y **aristas**; se estudia con la matriz de adyacencia y métricas (grado, transitividad, distancia).
- **Comunidades:** grupos de nodos muy conectados entre sí. Girvan–Newman las encuentra quitando las aristas con más intermediación; la **modularidad** mide qué tan buena es la partición.
- **Presentación:** la guía menciona Tableau, TIBCO Spotfire y CARTO. Complementos: R Markdown, Shiny y Quarto.
- **Imprecisiones de la guía:** igraph **no** cuenta desde 0 en R; varias funciones están deprecadas; hay una errata de "pasado" donde debe decir "futuro" (sección 8).

## 2. Ruta de estudio

1. BI vs Business Analytics, KDD y CRISP-DM
2. Grafos y métricas (igraph)
3. Comunidades: Girvan–Newman y modularidad
4. Presentación de resultados
5. Way of Work y equivalencias
6. Imprecisiones de la guía y autoevaluación

## 📌 Aplicación profesional

- **Plataforma de domicilios:** la BI te dice cuántos pedidos hubo la semana pasada; la analítica estima la semana próxima. Una red de repartidores y restaurantes (quién comparte clientes con quién) revela comunidades que pueden ser zonas naturales de operación.
- **Clínica veterinaria:** una red de clientes y servicios (qué servicios se piden juntos) permite proponer paquetes.

Para tu perfil de BI: es el paso de "tablero descriptivo" a "análisis que anticipa". El visual de Power BI de red no es nativo; igraph te da las métricas y la partición que luego llevas a una tabla.

---

## 3. BI, Business Analytics y los procesos de análisis

### 3.1 BI vs Business Analytics

🟢 **En palabras simples:** BI mira hacia atrás ("¿qué pasó?"); Business Analytics mira hacia adelante ("¿qué va a pasar y qué hago?").

🔵 **Definición técnica (guía):** la BI informa y reacciona; la analítica predice y es proactiva. *(La guía dice "inferir lo que puede ocurrir en el **pasado**": es una errata; debe decir **futuro**.)*

### 3.2 KDD y CRISP-DM

| Proceso | Idea | Referencia |
|---|---|---|
| **KDD** | Proceso de descubrir conocimiento en bases de datos (selección, preprocesamiento, transformación, minería, interpretación) | Fayyad et al. (1996) |
| **CRISP-DM** | Seis fases: comprensión del negocio, comprensión de los datos, preparación, modelado, evaluación y despliegue | Wirth y Hipp (2000) |

### 3.3 Ejemplo en R: tendencia semanal de pedidos *(inventado)*

```r
pedidos <- c(120, 128, 135, 131, 142, 150, 149, 158)   # semanas 1 a 8
semana  <- 1:8
mean(pedidos)                      # 139.125 (BI: lo que pasó)
modelo <- lm(pedidos ~ semana)     # analítica: modelo
coef(modelo)                       # intercepto 116.25 ; pendiente 5.0833
summary(modelo)$r.squared          # 0.9414
predict(modelo, data.frame(semana = c(9, 10, 20)), interval = "prediction")
```

Cifras verificadas en Python:

| Medida | Valor |
|---|---|
| Media semanas 1–8 | 139,125 |
| Última semana vs anterior | +9 (+6,04 %) |
| Intercepto / pendiente | 116,25 / 5,0833 |
| R² | 0,9414 |
| Semana 9 | 162,0 (PI 151,589–172,411) |
| Semana 10 | 167,083 (155,928–178,239) |
| Semana 20 | 217,917 (196,431–239,403) |

**Lectura:** BI describe (media y variación). La analítica proyecta, y el intervalo de predicción **se abre** cuanto más lejos se predice. **Extrapolar a la semana 20 con 8 datos** es arriesgado: el modelo solo vio las semanas 1–8.

---

## 4. Grafos y métricas con igraph

### 4.1 Conceptos

🟢 Un **grafo** es un conjunto de **nodos** (vértices) unidos por **aristas**. Sirve para representar relaciones: quién compra con quién, qué servicio se pide junto con cuál.

🔵 **Definiciones:**

| Término | Significado |
|---|---|
| Grafo dirigido / no dirigido | Las aristas tienen sentido o no |
| Ponderado | Las aristas tienen un peso |
| Conexo | Hay camino entre cualquier par de nodos |
| Árbol | Grafo conexo sin ciclos |
| Matriz de adyacencia | Tabla nodo × nodo con 1 si hay arista |

### 4.2 Red de juguete (propia)

8 nodos; dos grupos de 4 (1-2-3-4 y 5-6-7-8) unidos por el puente 4-5.

```r
library(igraph)
g <- make_graph(c(1,2, 1,3, 2,3, 2,4, 3,4,
                  5,6, 5,7, 6,7, 6,8, 7,8,
                  4,5), directed = FALSE)

ecount(g)                      # 11 aristas
degree(g)                      # 2 3 3 3 3 3 3 2
degree_distribution(g)         # 0.00 0.00 0.25 0.75
transitivity(g, type = "global")   # 0.6
transitivity(g, type = "local")    # 1.00 0.67 0.67 0.33 0.33 0.67 0.67 1.00
mean_distance(g)               # 2.2143
diameter(g)                    # 5
edge_density(g)                # 0.3929
```

Verificado en Python:

| Métrica | Valor | Cómo leerla |
|---|---|---|
| Aristas | 11 | |
| Grados | 2 3 3 3 3 3 3 2 | Los nodos 1 y 8 tienen solo 2 vecinos |
| Distribución del grado | 0,25 con grado 2; 0,75 con grado 3 | |
| Transitividad global | 0,6 | 4 triángulos sobre 20 tripletas |
| Transitividad local | 1; 0,67; 0,67; 0,33; 0,33; 0,67; 0,67; 1 | 4 y 5 tienen la más baja: conectan los dos grupos |
| Distancia media | 2,2143 | Pasos medios entre pares |
| Diámetro | 5 | Camino más largo (1 a 8 pasando por el puente) |
| Densidad | 0,3929 | 11 de 28 aristas posibles |

### 4.3 Errores comunes

- **"igraph cuenta los vértices desde 0":** la guía lo dice, pero en R se cuenta **desde 1** (la propia guía usa `vids="10"` en un grafo de 10 nodos). La frase en la documentación parece heredada de la biblioteca C **[verificar con `?graph_from_adjacency_matrix`]**.
- **Funciones deprecadas** (la guía usa nombres antiguos): `graph.adjacency` → `graph_from_adjacency_matrix` (deprecada desde igraph 2.0.0); `average.path.length` → `mean_distance`; `degree.distribution` → `degree_distribution`. También `layout.circle` → `layout_in_circle` y `layout.fruchterman.reingold` → `layout_with_fr` (no las verifiqué en la tabla oficial; confirmar).
- **Matriz simétrica:** con `mode = "undirected"` la matriz debe ser simétrica desde igraph 1.6.0; usa `mode = "max"` si no lo es.
- **"80 % de los datos son desestructurados":** la guía no cita fuente; no la repitas sin una.

---

## 5. Comunidades

### 5.1 Girvan–Newman

🟢 Una comunidad es un grupo de nodos más conectados entre sí que con el resto. Girvan–Newman las encuentra **cortando los puentes**.

🔵 **Algoritmo** (Girvan y Newman, 2002): calcula la **intermediación de arista** (cuántos caminos más cortos pasan por ella); quita la de mayor valor; recalcula; repite; el resultado es un dendrograma.

**Intermediación de aristas en la red de juguete:**

| Aristas | Intermediación |
|---|---|
| Puente 4-5 | 16 |
| 2-4, 3-4, 5-6, 5-7 | 7,5 |
| 1-2, 1-3, 6-8, 7-8 | 3,5 |
| 2-3, 6-7 | 1,0 |

El puente tiene el valor más alto: se quita primero, y quedan dos grupos.

### 5.2 Modularidad *(Newman, 2006)*

🔵 **Q** compara la fracción de aristas dentro de los grupos con la que habría por azar. Cuanto más alta, mejor la partición.

| Partición | Q |
|---|---|
| {1,2,3,4} y {5,6,7,8} | 0,4091 (= 10/11 − 0,5) |
| Un solo grupo | 0 |
| {1,2,5,6} y {3,4,7,8} (mala) | −0,1364 |

### 5.3 En R

```r
ceb <- cluster_edge_betweenness(g)
membership(ceb)        # 1 1 1 1 2 2 2 2
modularity(ceb)        # 0.4091
fg  <- cluster_fast_greedy(g)
cl  <- cluster_louvain(g)
sizes(ceb)
```

En la red de juguete, `cluster_edge_betweenness`, `cluster_fast_greedy` y Louvain dan la **misma** partición (verificado en Python con los algoritmos equivalentes; en R confirma con tus propios resultados).

**Imprecisión de la guía:** dice que hay que indicar el mínimo y el máximo de grupos; `cluster_edge_betweenness` **no lo pide**: se corta con `cut_at(ceb, no = 2)`. **[confirmar con `?cluster_edge_betweenness`]**.

---

## 6. Presentación de resultados

La guía menciona **Tableau**, **TIBCO Spotfire** y **CARTO** (descripciones de una versión fechada; algunos detalles no se leyeron con claridad **[verificar]**).

**Complementos** *(no oficiales)*:

| Herramienta | Para qué | Referencia |
|---|---|---|
| R Markdown / Quarto | Informe reproducible con código y resultados | Xie et al. (2018) |
| Shiny | Aplicación interactiva en R | Wickham (2021) |
| ggplot2 | Gráficos (lo veremos en las unidades 4 a 12) | — |

**Aviso importante:** Microsoft documenta que los **visuales de R y Python en Power BI se retiran en mayo de 2027** (los informes ya publicados en el servicio dejarán de funcionar). Si tu entrega a futuro depende de eso, planifica una alternativa **[verificar fecha en la documentación de Microsoft antes de comprometer un diseño]**.

**Presentar una red:** color por comunidad, tamaño por grado, pocas etiquetas, evitar el "*hairball*" (madeja de aristas ilegible).

```r
set.seed(1)
V(g)$color <- c("#1F6FB2", "#E07B39")[membership(ceb)]
V(g)$size  <- 10 + 4 * degree(g)
png("red_comunidades.png", width = 900, height = 650)
plot(g, layout = layout_with_fr(g), vertex.label.color = "white")
dev.off()
```

![Red de juguete por comunidades](../img/red_comunidades.png)

*(Figura generada con Python/networkx por `codigo/red_toy_comunidades.py`; el código R de arriba produce algo equivalente.)*

---

## 🗺️ Way of Work — De relaciones a comunidades y a una figura

Checklist para analizar una red de relaciones (por ejemplo, clientes que comparten servicios).

| Paso | Qué hago | Función en R |
|---|---|---|
| 1. Pregunta | ¿Qué relación represento y qué decisión apoya? | — |
| 2. Aristas | Armar la lista de pares (nodo A, nodo B) desde la tabla de origen | `data.frame`, `graph_from_data_frame` |
| 3. Construir y revisar | Número de nodos y aristas, ¿dirigido?, ¿conexo? | `vcount`, `ecount`, `is_connected` |
| 4. Métricas | Grado, transitividad, distancia media | `degree`, `transitivity`, `mean_distance` |
| 5. Comunidades | Detectar y medir la calidad | `cluster_edge_betweenness`, `modularity` |
| 6. Comparar algoritmos | ¿Coinciden las particiones? | `cluster_fast_greedy`, `cluster_louvain` |
| 7. Presentar | Color = comunidad, tamaño = grado, sin hairball | `plot`, `layout_with_fr` |

**Aviso:** la modularidad solo mide qué tan buena es la partición para **esa** red; una Q alta no dice que las comunidades tengan sentido de negocio. Valídalas con alguien del área.

---

## 7. Equivalencias R · SQL · DAX *(complemento)*

| Tarea | R | SQL | DAX / Power BI |
|---|---|---|---|
| Media de pedidos | `mean(pedidos)` | `AVG(pedidos)` | `AVERAGE(...)` |
| Pendiente de tendencia | `coef(lm(y ~ x))` | `REGR_SLOPE(y, x)` | Línea de tendencia en el visual (el valor no se expone directamente) **[verificar]** |
| Grado de un nodo | `degree(g)` | `COUNT(*) ... GROUP BY nodo` sobre la tabla de aristas | `COUNTROWS` con filtro |

## 8. Imprecisiones de la guía (resumen)

- "Inferir lo que puede ocurrir en el **pasado**": debe decir futuro.
- "igraph cuenta los vértices desde 0": en R, desde 1.
- Funciones deprecadas y `mode = "undirected"` con matriz no simétrica.
- "Hay que fijar el número mínimo y máximo de grupos": no lo pide `cluster_edge_betweenness`.
- "80 % de los datos son desestructurados": sin fuente.
- La matriz de adyacencia de 10 × 10 no se lee en el PDF; sus resultados no se pueden reproducir.

## 9. Conexiones con lo ya estudiado

- **R, UD1 y UD2:** `lm` y `summary` (UD1 y UD2) son el modelo de la sección 3.3; ETL (UD2) es el paso que arma la lista de aristas.
- **Viz, UD3:** la dispersión y las líneas muestran la tendencia; la red tiene sus propias reglas (color, tamaño, sin hairball).
- **Minería de datos (T3):** si en esa asignatura trabajaste un proceso de minería, compáralo con las fases de KDD y CRISP-DM de la sección 3.2 **[verificar en tus notas de T3]**.

---

## 10. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

Las preguntas de los cuatro bloques se respondieron en el chat. Ideas clave:

1. **BI vs Business Analytics:** informar sobre lo que ocurrió vs predecir y actuar.
2. **Grafo:** nodos y aristas; la matriz de adyacencia los resume; el grado cuenta vecinos; la transitividad mide cuánto se cierran los triángulos.
3. **Girvan–Newman:** quita la arista de mayor intermediación (el puente) y recalcula; la **modularidad** dice qué tan buena es la partición (0,4091 en la red de juguete).
4. **Presentación:** elegir la herramienta por la audiencia (informe estático, app interactiva o tablero); la red se presenta con color por comunidad y tamaño por grado.

## 🧠 Lo que debes recordar

- BI informa; analítica predice. KDD y CRISP-DM ordenan el trabajo.
- Grafo = nodos + aristas. Métricas: grado, transitividad, distancia media.
- Comunidades: Girvan–Newman (quitar el puente), modularidad Q para medir.
- En igraph para R los vértices se cuentan desde 1.
- Presenta la red con color por comunidad y tamaño por grado, sin hairball.
- Extrapolar lejos del rango observado es arriesgado.

## Referencias (APA 7)

Fayyad, U., Piatetsky-Shapiro, G., y Smyth, P. (1996). From data mining to knowledge discovery in databases. *AI Magazine, 17*(3), 37–54.

Girvan, M., y Newman, M. E. J. (2002). Community structure in social and biological networks. *Proceedings of the National Academy of Sciences, 99*(12), 7821–7826.

Kolaczyk, E. D., y Csárdi, G. (2020). *Statistical analysis of network data with R* (2.ª ed.). Springer.

Newman, M. E. J. (2006). Modularity and community structure in networks. *Proceedings of the National Academy of Sciences, 103*(23), 8577–8582.

Wickham, H. (2021). *Mastering Shiny*. O'Reilly Media.

Wirth, R., y Hipp, J. (2000). CRISP-DM: Towards a standard process model for data mining. En *Proceedings of the 4th International Conference on the Practical Applications of Knowledge Discovery and Data Mining* (pp. 29–39).

Xie, Y., Allaire, J. J., y Grolemund, G. (2018). *R Markdown: The definitive guide*. Chapman & Hall/CRC.

> Los títulos de la bibliografía de artículos de la asignatura no se leyeron con claridad en el PDF **[verificar]**.
