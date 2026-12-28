# UD06 · Elementos gráficos IV — Presentación y Visualización de Datos (T4)

> **Fuente:** guía académica "Unidad 6 – Elementos gráficos" (LMS UDaVinci, 12 pp.). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son de la asignatura, no de la unidad) y no traen material específico de treemap, redes, nubes de palabras o infografías. El texto del PDF se extrajo con párrafos mezclados (treemap, gráficos sociales, nube de palabras e infografías): lo que no se pudo reconstruir está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión (sección 10). Semana 6: **sin foro y sin actividad práctica**.
> **Código:** el script [`codigo/elementos_graficos_iv.py`](../codigo/elementos_graficos_iv.py) se **ejecutó** y generó las tres figuras (con **datos inventados**, solo para ilustrar) y verificó las cifras de los ejemplos.
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.

---

## 1. Resumen ejecutivo

- La unidad trae cuatro formas de mostrar lo que no cabe bien en barras o líneas: **treemap** (jerarquía y parte-todo), **gráfico social o red** (conexiones), **nube de palabras** (texto) e **infografía** (una historia completa).
- **Treemap:** rectángulos anidados; el **área** es la cantidad y el **color** otra variable. Sirve con muchas categorías; con diferencias pequeñas, mejor barras ordenadas.
- **Red:** nodos y aristas; el **grado** de un nodo es su número de conexiones y la **densidad** dice qué tan conectada está la red.
- **Nube de palabras:** sirve para explorar texto, no para concluir; fragmenta los conceptos y su posición y color no significan nada.
- **Infografía:** clara, secuencial, con tipografía legible y recursos que aportan valor; la guía las clasifica por propósito, estructura y contenido.
- **Imprecisiones de la guía:** "gráfico social" no es un término estándar, el "80 %" de la información visual no trae fuente, y la unidad presenta la nube de palabras sin sus limitaciones (sección 8).

## 2. Ruta de estudio

1. Treemap
2. Gráficos sociales (redes)
3. Nube de palabras
4. Infografías
5. Cuándo usar cada uno y Way of Work
6. Imprecisiones y autoevaluación

## 📌 Aplicación profesional

- **Plataforma de domicilios:** el treemap muestra cómo se reparten los pedidos por categoría y subcategoría; la red, los clientes que se refieren entre sí; la nube, un primer vistazo a las reseñas; la infografía, el resumen de una página para gerencia.
- **Clínica veterinaria:** las reseñas de los clientes se resumen mejor con barras por tema que con una nube de palabras.
- **Power BI:** el treemap es un visual nativo (Grupo y Valores); la red y la nube suelen requerir visuales personalizados **[verificar]**. La infografía se arma como una página del informe con una idea por bloque.

---

## 3. Treemap

- Es una técnica de visualización de datos jerárquicos: cada nodo es un rectángulo cuya **área es proporcional a un atributo**, como el tamaño (Shneiderman, 1992). Aprovecha todo el espacio disponible.
- La guía lo describe así: rectángulos (nodos o "ramas"), con las "hojas" anidadas dentro; **las dimensiones y el color** se calculan con variables cuantitativas; el rectángulo de mayor nivel representa la categoría principal y se subdivide en subcategorías.
- Sirve para **parte-todo con muchas categorías**. Comparar áreas es menos preciso que comparar longitudes.

![Treemap de dos niveles](../img/treemap_jerarquico.png)

*(Datos inventados; el script comprueba que cada área coincide con su participación en el total de 700 mil pedidos.)*

| Categoría | Subcategoría | Miles de pedidos | % del total |
|---|---|---|---|
| Restaurantes (71,4 %) | Comida rápida | 300 | 42,9 |
| | Saludable | 120 | 17,1 |
| | Postres | 80 | 11,4 |
| Mercado (21,4 %) | Frutas | 90 | 12,9 |
| | Aseo | 60 | 8,6 |
| Farmacia (7,1 %) | OTC | 50 | 7,1 |

**Lectura:** comida rápida ocupa casi la mitad del rectángulo; Farmacia es una sola caja pequeña. **Decisión:** revisar la oferta de saludables y postres, que juntas pesan 28,6 % (200 de 700 mil).

⚠️ **Cuidado:** valores casi iguales (por ejemplo, 17 % y 15 %) no se distinguen por el área; no sirve con valores negativos; con muchas categorías pequeñas se vuelve ilegible. En **UD5** ya vimos el treemap con área = ventas y color = margen.

## 4. Gráficos sociales (redes)

- Un grafo es una abstracción de las conexiones entre objetos: tiene **nodos** (las cosas) y **aristas** (las relaciones). La guía lo llama también "red" y cita a Fitzpatrick **[verificar la cita]**.
- **Grado** de un nodo: número de aristas conectadas a él (Newman, 2010). **Densidad:** aristas reales sobre aristas posibles, 2·E / (n·(n−1)).
- Ejemplos de la guía: redes de usuarios y de comunidades, y un mapa de conexiones entre empresas de un sector con relaciones de proveedor-cliente, fusión o adquisición. Menciona los "seis grados de separación" sin fuente **[verificar]**.

![Red de seis clientes](../img/red_clientes.png)

*(Datos inventados: seis clientes y seis relaciones de referido.)*

| Medida | Resultado | Cómo se lee |
|---|---|---|
| Grado | A = 4; B = C = E = 2; D = F = 1 | A es el nodo central |
| Densidad | 2·6 / (6·5) = **0,4** | Hay el 40 % de las conexiones posibles |
| Camino más corto F → D | **3 saltos** (F–E–A–D) | F llega a D pasando por A |

⚠️ **Cuidado:** un grafo con muchos nodos se convierte en una "bola de pelo" ilegible; filtra, agrupa o muestra solo las métricas.

## 5. Nube de palabras

- Presenta datos como palabras, donde el tamaño depende del **peso**, normalmente la frecuencia (definición de la guía, con fuente IBM).
- Es popular porque es fácil de generar a partir de un texto. Úsala para una **primera mirada exploratoria**.

![Nube de palabras frente a barras por tema](../img/nube_vs_barras.png)

*(Datos inventados: 10 reseñas de clientes.)*

| | Nube (palabras) | Barras (temas) |
|---|---|---|
| Lo más grande | "tarde" (3) y "excelente" (3), parecen empatadas | **Retraso: 6 de 10 reseñas** |
| Qué pasa con el retraso | Se reparte entre "tarde" (3), "demora" (2) y "demoró" (1) | Se agrupa en un solo tema |
| Qué significa la posición o el color | Nada | El orden por valor |

⚠️ **Cuidado:** según Hearst (2019), las nubes son malas para mostrar valores relativos y para resumir; Harris (2011) las considera dañinas cuando se presentan como hallazgo. Una reseña puede tener más de un tema, por eso las barras no suman 10.

## 6. Infografías

- **Definición de la guía:** un recurso visual que resume una colección de datos con gráficos e imágenes; "una imagen vale más que mil palabras".
- **Características:** información clara y concisa; paleta de colores equilibrada; información **secuencial**, que se entiende en una mirada rápida; tipografía legible; recursos que aportan valor al contenido.
- **Ventajas:** reducir la dificultad de las explicaciones, añadir valor a la comunicación, facilitar la comprensión en menos tiempo y optimizar procesos de trabajo.
- **Clasificación:**

| Criterio | Tipos |
|---|---|
| Por propósito | Informativas, educativas, comparativas, instructivas |
| Por estructura | Lineales, jerárquicas, radiales, diagramas de flujo |
| Por contenido | Estadísticas y datos, cronológicas, geográficas, comparativas |

- Cairo (2013) propone mirar la infografía como una herramienta funcional, con un proceso creativo y buenas prácticas detrás.

---

## 🗺️ Way of Work — Elegir el gráfico para jerarquía, relaciones, texto o historia

Checklist para no usar estos gráficos "porque se ven bien".

| Paso | Qué hago | Con qué |
|---|---|---|
| 1. Pregunta | ¿Peso de cada parte, quién se relaciona con quién, qué dice un texto o explicar un proceso completo? | Tabla de la sección 9 |
| 2. Jerarquía → treemap | Si hay muchas categorías con subcategorías; con pocas o con valores parecidos, barras ordenadas | `elementos_graficos_iv.py` |
| 3. Relaciones → red | Defino qué es un nodo y qué es una arista; calculo grado y densidad; no dibujo "bolas de pelo" | `networkx` |
| 4. Texto → conteo por tema | La nube solo explora; para decidir, cuento reseñas por tema y las muestro en barras | `Counter`, barras |
| 5. Historia → infografía | Una idea por bloque, orden de lectura claro y tipografía legible | Cairo (2013) |
| 6. Precisión | Si hay que comparar valores, uso longitud (barras), no área | Viz UD2 (precisión) |
| 7. Contexto | Título con la conclusión, fuente, leyenda y "datos ilustrativos" si aplica | Viz UD2 (contexto y narrativa) |

**Aviso:** si el gráfico no responde a una pregunta concreta, cámbialo por una tabla o por barras.

---

## 7. Equivalencias en BI y código *(complemento)*

| Tarea | Power BI | R (ggplot2) | Python |
|---|---|---|---|
| Treemap | Visual nativo Treemap | paquete `treemapify` **[verificar]** | `squarify` o un rectángulo calculado a mano (como en el script) |
| Red | Visual personalizado **[verificar]** | `igraph` / `ggraph` **[verificar]** | `networkx` (ejecutado) |
| Nube de palabras | Visual personalizado **[verificar]** | `wordcloud2` **[verificar]** | `wordcloud` (ejecutado; versión 1.9.6) |
| Conteo por tema | Medida DAX sobre una columna de tema | `count()` + `geom_col()` | `Counter` + `barh` |
| Infografía | Página del informe con cuadros de texto y visuales | (no aplica) | (no aplica) |

Los nombres de paquetes marcados **[verificar]** no los probé; confírmalos antes de usarlos en una entrega.

## 8. Precauciones sobre la guía

- **Nube de palabras sin sus límites:** la guía la presenta como una forma "atractiva" de ver el texto, pero no menciona que fragmenta conceptos, que la posición y el color no significan nada ni que no sirve para comparar valores (sección 5).
- **"Gráfico social" no es un término técnico estándar:** lo usual es *grafo*, *red* o *gráfico de redes sociales* **[verificar con el docente cómo lo evalúan]**.
- **Cifra sin fuente:** la guía dice que el 80 % de la información visual se recuerda; no trae fuente y no la verifiqué **[verificar]**. No la uses en una entrega sin respaldo.
- **Atribuciones sin cita:** "seis grados de separación" y la definición de grafo de Fitzpatrick aparecen sin referencia en la guía.
- **Treemap:** un rectángulo "representa dos valores numéricos" (área y color), pero la guía no advierte que el ojo compara mal las áreas ni que no admite valores negativos.
- **Párrafos mezclados en el PDF:** treemap, gráficos sociales, nube de palabras e infografías salieron revueltos; se reconstruyó la idea, no la redacción **[verificar]**.
- **Elemento multimedia de "Recuerda":** el cierre de la unidad trae un recurso que no se ve en el PDF **[verificar]**.
- **El ejercicio "Relaciona" del final** es una autoevaluación sin calificación (cinco conceptos con sus definiciones).

## 9. Elegir el gráfico según la pregunta

| Pregunta | Gráfico | Cuándo no |
|---|---|---|
| ¿Cuánto pesa cada parte en un total con muchas categorías? | Treemap | Pocas categorías o valores casi iguales |
| ¿Quién se relaciona con quién? | Red | Muchos nodos sin filtrar |
| ¿Qué temas aparecen en un texto? | Nube (exploración) y barras por tema (decisión) | Si hay que demostrar un hallazgo |
| ¿Cómo explico un proceso o un resultado completo? | Infografía | Si es una sola comparación de valores |

## 10. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *600 productos en categorías y subcategorías: ¿treemap o barras?* **Treemap** para la primera mirada: con 600 productos, las barras son ilegibles. **Ventaja:** muestra la jerarquía y el peso de cada parte con muchas categorías, aprovechando todo el espacio. **Limitación:** el ojo compara mal áreas de formas distintas (17 % frente a 15 %) y no admite valores negativos. Recomendación: treemap para la composición y barras ordenadas para las diferencias finas entre las principales categorías.
2. *Red de seis clientes en la que A se conecta con cuatro: ¿qué mide el grado de A y qué calcularías para toda la red?* El **grado** es el número de conexiones: A, con 4 de 5 posibles, es el **nodo central** (si deja de participar, la red se fragmenta). Para la red completa, la **densidad**, 2·aristas / (n·(n−1)) = 2·6 / (6·5) = **0,4**; además, el camino más corto entre nodos lejanos (de F a D, 3 saltos).
3. *Nube de palabras de reseñas para una reunión: ¿qué dos problemas tiene y qué usarías para complementarla?* (a) **Fragmenta los conceptos**: "tarde", "demora" y "demoró" cuentan por separado; en el ejemplo, 6 de 10 reseñas hablan de retraso, pero la nube muestra "tarde" y "excelente" empatadas. (b) **La posición y el color no significan nada** y el tamaño por frecuencia no es un hallazgo. Complemento: una **tabla o barras por tema** con el porcentaje de reseñas de cada uno; la nube, solo como apoyo o portada.

## 11. Actividad de la semana

Esta semana **no hay foro ni actividad práctica**. El cierre de la guía es un ejercicio de autoevaluación "Relaciona" (treemapping, infografía, gráfico social, nube de palabras y su objetivo), sin calificación.

## 12. Conexiones con lo ya estudiado

- **UD2 (Viz):** precisión (comparar con longitud mejor que con área), contexto y narrativa (título, fuente).
- **UD3 y UD4 (Viz):** la dispersión y el histograma comparan valores; aquí se muestran jerarquías, relaciones y texto.
- **UD5 (Viz):** treemap de ventas y margen; en esta unidad se añade el segundo nivel de la jerarquía.
- **R, UD3 (T4):** redes y comunidades (`igraph`); aquí el grado y la densidad como medidas básicas.
- **R, UD6 (T4):** el título de cualquiera de estos gráficos se escribe con `labs()` y se alinea con `plot.title.position`.
- **Minería de datos (T3):** el PLN cuenta palabras y temas; aquí se visualiza.

## 🧠 Lo que debes recordar

- **Treemap:** rectángulos anidados; área = cantidad; color = otra variable; parte-todo con muchas categorías.
- **Red:** nodos y aristas; **grado** = número de conexiones; **densidad** = aristas reales / posibles.
- **Nube de palabras:** exploración, no conclusión. Si el mensaje importa, cuenta los temas y muéstralos en barras.
- **Infografía:** clara, secuencial, con tipografía legible y cada recurso con función.
- Antes de elegir, pregunta: ¿qué debe entender quien lo mire?

## Referencias (APA 7)

Cairo, A. (2013). *The functional art: An introduction to information graphics and visualization*. New Riders.

Harris, J. (2011, 13 de octubre). Word clouds considered harmful. *Nieman Journalism Lab*. https://www.niemanlab.org/2011/10/word-clouds-considered-harmful/

Hearst, M. (2019, 23 de abril). Word clouds: We can't make them go away, so let's improve them. *UC Berkeley School of Information*. https://www.ischool.berkeley.edu/news/2019/word-clouds-we-cant-make-them-go-away-so-lets-improve-them

Knaflic, C. N. (2017). *Storytelling con datos: Visualización de datos para profesionales* (L. Garín Fominaya, Trad.). Anaya Multimedia. (Obra original publicada en 2015)

Microsoft. (s. f.). *Treemaps in Power BI*. Microsoft Learn. https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-treemaps

Newman, M. E. J. (2010). *Networks: An introduction*. Oxford University Press.

Shneiderman, B. (1992). Tree visualization with tree-maps: 2-d space-filling approach. *ACM Transactions on Graphics, 11*(1), 92–99. https://doi.org/10.1145/102377.115768

Universidad DaVinci. (s. f.). *Elementos gráficos* [Material de la Unidad 6]. Presentación y Visualización de Datos. LMS Universidad DaVinci.

> Pendiente de confirmar: la editorial y el año exacto de la traducción de Knaflic (2017) en tu ejemplar, el enlace de Microsoft Learn (verificado por búsqueda, no abierto completo) y la fecha de Harris (2011), tomada de la ficha de Nieman Lab. La definición de "grado" se tomó de las notas de la Universidad de Bath que remiten al capítulo 6 de Newman (2010); verifica la página en tu ejemplar.
