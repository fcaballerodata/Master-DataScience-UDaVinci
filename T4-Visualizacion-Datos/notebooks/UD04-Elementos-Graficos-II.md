# UD04 · Elementos gráficos II — Presentación y Visualización de Datos (T4)

> **Fuente:** guía académica "Unidad 4 – Elementos gráficos II" (LMS UDaVinci, 20 pp.). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son de la asignatura, no de la unidad). El texto del PDF se extrajo con partes mezcladas; lo que no se leyó con claridad está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión (sección 10). Semana 4: con **Foro 1** (ver [`foros/Foro1-Herramientas-Tecnologicas.md`](../foros/Foro1-Herramientas-Tecnologicas.md)); sin actividad práctica.
> **Código:** el script `codigo/histograma_y_bala.py` se **ejecutó** y generó las dos figuras (con **datos inventados**, solo para ilustrar).
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.

---

## 1. Resumen ejecutivo

- Cinco gráficos para preguntas específicas: **burbuja** (tres variables), **Gantt** (tareas en el tiempo), **histograma** (distribución de una variable continua), **bala** (indicador contra su meta) y **mapas** (patrones geográficos).
- **Idea central:** cada gráfico responde a una pregunta: distribución, comparación, evolución o ubicación.
- **Complementos:** Few (2013) para el gráfico de bala; Sturges (1926) y Freedman y Diaconis (1981) para el número de clases del histograma; Monmonier (2018) para los engaños de los mapas.
- **Imprecisiones de la guía:** las "barras simples, compuestas y agrupadas" no son histogramas; el Gantt no "garantiza" resultados; con clases de ancho desigual la altura debe ser densidad (sección 8).

## 2. Ruta de estudio

1. Burbuja
2. Gantt
3. Histograma (y cuántas clases)
4. Bala
5. Mapas
6. Elegir según la pregunta + Way of Work
7. Precauciones, foro y autoevaluación

## 📌 Aplicación profesional

| Gráfico | Visual en Power BI | Ejemplo (plataforma de domicilios / clínica veterinaria) |
|---|---|---|
| Burbuja | Dispersión con el campo **Tamaño** | Tiempo de entrega vs calificación, tamaño = volumen por zona |
| Gantt | No hay uno nativo equivalente; existen visuales de AppSource **[verificar]** | Plan de apertura de una sede |
| Histograma | Agrupaciones (*bins*) sobre un campo numérico | Distribución del tiempo de entrega |
| Bala | Suele usarse en lugar del medidor; en AppSource **[verificar]** | Ventas del mes contra la meta |
| Mapa | Mapa y mapa coroplético | Pedidos por zona |

---

## 3. Gráfico de burbuja

🟢 **En palabras simples:** una dispersión donde el tamaño del círculo suma una tercera variable.

🔵 **Definición técnica (guía):** variación del gráfico de dispersión que representa **tres dimensiones** en un plano de dos. Ambos ejes son de **valores** (no de categorías). Elementos: ejes y sus títulos, título del gráfico, etiquetas de datos, barras de error, cuadrícula, leyenda y línea de tendencia. La guía menciona usos en análisis financiero y versiones en 3D.

**Cómo leerlo:** posición (x, y) + área = tercera variable.

⚠️ **Cuidado:**
- El tamaño debe ser proporcional al **área**, no al diámetro; si no, exagera.
- Evita 3D: el volumen se lee peor que el área, y esta peor que la posición (UD3).
- No lo uses si los tamaños son casi iguales o si el tamaño no aporta al mensaje.

## 4. Gráfico de Gantt

🟢 **En palabras simples:** un calendario de barras: cada tarea es una barra entre su fecha de inicio y de fin.

🔵 **Definición técnica (guía):** herramienta visual que muestra las fases de un proyecto en un periodo. Combina un **diagrama de barras** horizontales con una **tabla de datos** (tareas, fechas, porcentajes de avance).

**Pasos que da la guía:** listar las tareas, definir fechas de inicio y fin, relacionar las tareas entre sí, asignar tiempos y responsables, usar objetivos SMART y verificar el progreso.

*(Complemento)* El nombre viene de Henry Gantt, que lo diseñó y popularizó hacia 1910–1915; la primera herramienta de este tipo fue el "harmonograma" de Karol Adamiecki, de 1896 (según el resumen consultado de Wikipedia; el dato histórico se cita como contexto, no como fuente primaria).

⚠️ La guía dice que el Gantt brinda precisión en el seguimiento y es "garantía de que las conclusiones y resultados sean los esperados". Es una exageración: **muestra** el plan y el avance; no garantiza resultados.

## 5. Histograma

🟢 **En palabras simples:** cuenta cuántos datos caen en cada rango, para ver la forma de la distribución.

🔵 **Definición técnica (guía):** gráfico de rectángulos adyacentes que representa la **distribución de frecuencias** de una variable **cuantitativa continua** (edad, peso, longitud, tiempo). El eje horizontal tiene los intervalos (clases) y el vertical, las frecuencias.

| Frecuencia | Qué es | Ejemplo de la guía |
|---|---|---|
| Absoluta | Número de casos en la clase | 10 personas de 18 años |
| Relativa | Absoluta ÷ total de casos | 10 ÷ 100 = 0,1 |

### 5.1 Ejemplo de la guía (300 estudiantes, puntaje mín. 33, máx. 97) — verificado

| Paso | Cálculo |
|---|---|
| Rango | 97 − 33 = **64** |
| Número de intervalos | 5 |
| Amplitud | 64 ÷ 5 = 12,8 → **13** |
| Intervalos | 33–45, 46–58, 59–71, 72–84, 85–97 |

La tabla de frecuencias de la guía no se leyó en el PDF **[verificar]**.

### 5.2 ¿Cuántas clases? *(complemento)*

La **regla de Sturges** da ⌈log₂ n⌉ + 1 clases; con n = 300 son **10**, el doble de las 5 del ejemplo. Sturges la publicó en 1926 en el *Journal of the American Statistical Association* (21(153), 65–66). Hyndman (1995) señala que esta regla produce histogramas demasiado suavizados. La regla de **Freedman–Diaconis** usa el rango intercuartílico y propone un ancho de 2·IQR/n^(1/3).

Con mis datos inventados (tiempos de entrega, n = 300): Sturges → 10 clases; Freedman–Diaconis → ancho ≈ 4,33 min (≈ 13 clases). Los conteos según el número de clases:

| Clases | Conteos |
|---|---|
| 5 | 42, 99, 105, 40, 14 |
| 10 | 12, 30, 45, 54, 55, 50, 25, 15, 11, 3 |

![Histograma: número de clases](../img/histograma_clases.png)

*(Datos inventados; generado por `codigo/histograma_y_bala.py`.)*

**Lección:** con pocas clases se pierde la forma; con demasiadas, aparece ruido. Prueba varios anchos antes de concluir.

## 6. Gráfico de bala

🟢 **En palabras simples:** una barra que dice "dónde estoy, cuál es la meta y si eso es bueno o malo".

🔵 **Definición técnica:** variante del gráfico de barras creada por Stephen Few para **reemplazar los medidores y velocímetros** de los tableros. Su diseño lineal ocupa poco espacio y se lee más eficientemente que un medidor circular (Few, 2013). Partes:

| Parte | Función |
|---|---|
| Etiqueta de texto | Nombra la medida |
| Escala cuantitativa | Eje lineal con marcas |
| Medida principal | La barra |
| Medida(s) comparativa(s) | Marca de meta (una o dos, opcionales) |
| Rangos de fondo | De 2 a 5 bandas que declaran el estado cualitativo (malo, aceptable, bueno) |

![Gráfico de bala](../img/grafico_bala.png)

*(Datos inventados: ventas 78 frente a la meta 90.)*

## 7. Mapas

| Tipo | Qué muestra | Cuándo usarlo | Cuidado |
|---|---|---|---|
| **Coropletas** | Color por región según una variable | **Tasas** o proporciones por región | Las regiones grandes dominan la vista; no sirven para hacer rankings |
| **Símbolos proporcionales** | Un círculo por punto (latitud y longitud) | Datos en puntos específicos | Se solapan: usar transparencia |

La guía añade que toda **proyección** deforma la esfera al pasarla a 2D. *(Complemento)* Monmonier (2018), en la tercera edición de *How to lie with maps*, examina cómo la tecnología ofrece nuevas oportunidades de engaño cartográfico.

---

## 🗺️ Way of Work — Elegir y revisar un gráfico específico (histograma, bala o mapa)

Checklist para no usar estos gráficos "porque se ven bien".

| Paso | Qué hago | Con qué |
|---|---|---|
| 1. Pregunta | ¿Distribución, cumplimiento de meta, progreso en el tiempo o ubicación? | Tabla de la sección 9 |
| 2. Tipo de variable | Histograma solo con variable continua; mapa solo si hay geografía | — |
| 3. Dato correcto | Mapas: **tasas**, no totales; bala: tener una meta definida | — |
| 4. Parámetros | Histograma: probar varios números de clases (Sturges, Freedman–Diaconis); bala: máximo 5 rangos | `plt.hist(bins=...)` · `geom_histogram(binwidth=...)` |
| 5. Escala honesta | Burbujas por área; barras desde 0; clases de ancho desigual → densidad | UD2 (precisión) |
| 6. Contexto | Título con la conclusión, unidades, fecha de corte y fuente | UD2 (contexto y narrativa) |
| 7. Revisar | ¿Se entiende en 5 segundos sin explicación? | Prueba con alguien no técnico |

**Aviso:** si el gráfico no responde a una pregunta concreta, cámbialo por una tabla o por barras.

---

## 8. Precauciones sobre la guía

- **"Tipos de histograma":** la guía lista ojiva porcentual, barras simples, compuestas y agrupadas, y polígono de frecuencias. Las **barras simples, compuestas y agrupadas son gráficos de barras** (de categorías), no histogramas.
- **Clases desiguales:** si los anchos son distintos, la altura debe ser densidad (frecuencia ÷ ancho); si no, el área engaña.
- **Número de clases:** 5 para n = 300 es poco (Sturges: 10).
- **Gantt como "garantía":** muestra el plan; no asegura resultados.
- **Burbuja:** tamaño por área; sin 3D.
- **Coropletas:** usar tasas, no totales.
- **Bala:** sin meta definida no tiene sentido; máximo cinco rangos.
- **Texto de Gantt, histograma y bala** salió mezclado en el PDF **[verificar]**. La actividad de relacionar columnas del final es la autoevaluación del campus; no se resuelve aquí.

## 9. Elegir el gráfico según la pregunta

| Pregunta | Gráfico |
|---|---|
| ¿Se relacionan x e y, y pesa una tercera variable? | Burbuja |
| ¿Cómo va el proyecto contra el plan? | Gantt |
| ¿Cómo se distribuyen los tiempos de entrega? | Histograma |
| ¿Llegamos a la meta de ventas? | Bala |
| ¿Dónde se concentran los pedidos? | Mapa |

## 10. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *300 tiempos de entrega: ¿qué gráfico y cuántas clases? ¿Qué pasa con 3?* Histograma (variable continua); unas 10 clases (Sturges con n = 300), probando 8 o 12. Con 3 clases se aplana la forma y no se ven colas ni dos picos; en los datos inventados, con 5 clases ya salía 42, 99, 105, 40, 14, mucho más tosco que con 10.
2. *Mapa de coropletas con **totales** de pedidos por departamento.* Los totales dependen del tamaño de la región y las coropletas no sirven para rankings; las regiones grandes dominan la vista. Cambiar a una **tasa** (por 1.000 habitantes o por cliente activo); para comparar cuánto vende cada departamento, barras ordenadas; con puntos con coordenadas, símbolos proporcionales.
3. *Bala vs barra simple.* La bala añade meta y de 2 a 5 rangos de fondo: se ve el valor, si llegó a la meta y en qué nivel está. Few la propuso para reemplazar los medidores, que ocupan mucho espacio, se leen peor (ángulo y área) y informan poco.

## 11. Foro 1 de la semana

El **Foro 1 — Herramientas tecnológicas** se respondió con base en el informe de mercado de ciencia de datos y análisis predictivo 2026 (Research and Markets, 2026). El texto completo, con las preguntas tal cual aparecen en el campus, está en [`foros/Foro1-Herramientas-Tecnologicas.md`](../foros/Foro1-Herramientas-Tecnologicas.md).

## 12. Conexiones con lo ya estudiado

- **UD2 y UD3 (Viz):** precisión (ejes y áreas), contexto y narrativa; la burbuja extiende la dispersión de UD3.
- **R, UD2 (T4):** el histograma y la normalidad (`shapiro.test`) se complementan: mirar la forma antes de usar una prueba.
- **R, UD4 (T4):** `geom_histogram(binwidth = ...)` es el equivalente directo en ggplot2.
- **ADME (T2):** frecuencias absolutas, relativas y acumuladas (la ojiva) son estadística descriptiva.

## 🧠 Lo que debes recordar

- Burbuja = dispersión + tamaño (por área); sin 3D.
- Gantt = tareas en el tiempo + avance; muestra el plan, no garantiza resultados.
- Histograma = distribución de una variable continua; clases juntas; el número de clases cambia la forma.
- Bala = barra + meta + 2 a 5 rangos; reemplaza medidores.
- Mapas: coropletas para tasas por región; símbolos proporcionales para puntos; toda proyección deforma.
- Cada gráfico responde a una pregunta: distribución, comparación, evolución o ubicación.

## Referencias (APA 7)

Few, S. (2013). *Bullet graph design specification*. Perceptual Edge. http://www.perceptualedge.com/articles/misc/Bullet_Graph_Design_Spec.pdf

Freedman, D., y Diaconis, P. (1981). On the histogram as a density estimator: L2 theory. *Zeitschrift für Wahrscheinlichkeitstheorie und Verwandte Gebiete, 57*(4), 453–476. https://doi.org/10.1007/BF01025868

Hyndman, R. J. (1995). *The problem with Sturges' rule for constructing histograms*. Monash University.

Monmonier, M. (2018). *How to lie with maps* (3.ª ed.). University of Chicago Press. https://doi.org/10.7208/chicago/9780226436081.001.0001

Research and Markets. (2026, 23 de enero). *Data science and predictive analytics market report 2026: Global industry size, share, trends, opportunity and forecast 2021-2031*. GlobeNewswire. https://www.globenewswire.com/news-release/2026/01/23/3224550/28124/en/Data-Science-and-Predictive-Analytics-Market-Report-2026-Global-Industry-Size-Share-Trends-Opportunity-and-Forecast-2021-2031.html

Sturges, H. A. (1926). The choice of a class interval. *Journal of the American Statistical Association, 21*(153), 65–66. https://doi.org/10.1080/01621459.1926.10502161

> Los títulos de la bibliografía de artículos de la asignatura no se leyeron con claridad en el PDF **[verificar]**.
