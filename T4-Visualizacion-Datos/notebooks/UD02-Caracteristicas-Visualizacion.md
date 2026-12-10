# UD02 · Características de la visualización — Presentación y Visualización de Datos (T4)

> **Fuente:** guía académica "Unidad 2 – Características de la visualización" (LMS UDaVinci, 12 pp.). Los documentos de Recursos y Bibliografía son los mismos de la Unidad 1 (son de la asignatura, no de la unidad). El texto del PDF se extrajo con partes mezcladas; lo que no se leyó con claridad está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión (resumen en la sección 11). Semana 2: sin foro ni actividad práctica; la unidad trae una actividad de relacionar columnas que corresponde a la autoevaluación del campus.
> **Código:** el script `codigo/explorar_vs_comunicar.py` se **ejecutó** y generó las dos figuras de este notebook (con **datos inventados**, solo para ilustrar).
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.

---

## 1. Resumen ejecutivo

- Una buena visualización transforma información compleja en una representación que se **entiende rápido**, sin sobrecarga, y que permite **decidir**.
- **Siete características** (guía): **claridad, sencillez, relevancia, precisión, contexto y narrativa, interactividad y estética**. La estética "no es el aspecto más importante".
- **Objetivos:** explorar y analizar, comunicar con claridad, resumir y sintetizar, persuadir y apoyar decisiones, identificar problemas y oportunidades. La guía añade una dimensión **motivadora** (captar atención, facilitar la comprensión, fomentar la creatividad, generar conexión emocional, impulsar la acción).
- **Resultados** que una visualización puede mostrar: patrones y tendencias, comparaciones entre grupos, distribuciones y frecuencias, anomalías y atípicos, relaciones entre variables, y resumen y síntesis.
- **Idea central:** **explorar ≠ comunicar**. Los mismos datos pueden pedir gráficos muy distintos según el objetivo.
- **Persuadir sí, distorsionar no:** la persuasión legítima se apoya en la **precisión**.
- **Complementos:** Cleveland y McGill (1984) sobre qué tan bien se leen distintas codificaciones visuales; el mantra de Shneiderman (1996) para la interactividad; y las cinco cualidades de Cairo (2016).

## 2. Ruta de estudio

1. Las siete características
2. Objetivos: explorar vs comunicar
3. Resultados y tipo de gráfico
4. Complementos: percepción, interactividad y cualidades
5. Código Python + Way of Work
6. Precauciones sobre la guía y autoevaluación

## 📌 Aplicación profesional

Esta unidad es la **lista de chequeo** con la que revisas cualquier tablero o presentación:

- **Plataforma de domicilios:** el tablero de operaciones (exploración, interactivo, denso) no es el mismo que la lámina de resultados para la gerencia (una idea, barras ordenadas, título con la conclusión).
- **Clínica veterinaria:** un informe mensual impreso no puede depender de filtros; el análisis exploratorio de citas sí necesita segmentadores.

En Power BI, cada característica tiene su traducción: precisión (eje desde 0 en barras), interactividad (segmentadores, *drill-through*, tooltips), narrativa (títulos y orden de las páginas).

---

## 3. Las siete características

🟢 **En palabras simples:** un gráfico es bueno si alguien lo entiende rápido y toma una buena decisión con él.

🔵 **Definición técnica:**

| Característica | Idea | Cómo se rompe | En Power BI |
|---|---|---|---|
| **Claridad** | El mensaje se entiende sin esfuerzo | Ejes sin etiquetas, leyenda ambigua | Títulos de ejes, etiquetas de datos |
| **Sencillez** | Quitar lo superfluo | Efectos 3D, adornos (*chartjunk*, UD1) | Menos visuales por página |
| **Relevancia** | Solo los datos que sirven al objetivo | 15 series en un gráfico | Filtros de página, Top N |
| **Precisión** | Valores y escalas fieles a los datos | Eje truncado que exagera la diferencia | Eje Y desde 0 en barras |
| **Contexto y narrativa** | Estructura lógica que guía al espectador | Un gráfico suelto sin título ni comparación | Título con la conclusión, línea de meta |
| **Interactividad** | Filtrar, ordenar, resaltar, ir al detalle | Dashboard estático para un análisis exploratorio | Segmentadores, *drill-through*, tooltips |
| **Estética** | Color, fuente y espacio bien usados | Colores que compiten por la atención | Tema coherente, paleta corta |

La guía aclara que la estética **no es lo más importante**, pero capta el interés y aumenta la participación. Es coherente con Tufte (UD1): la belleza sirve a la claridad, no al revés.

---

## 4. Objetivos: explorar vs comunicar

| Objetivo (guía) | Para qué | Para quién |
|---|---|---|
| **Exploración y análisis** | Descubrir patrones, tendencias, relaciones y anomalías no evidentes en los datos en bruto | Para ti (analista) |
| **Comunicación clara** | Transmitir mensajes sin sobrecarga informativa | Para otros |
| **Resumen y síntesis** | Condensar mucho en pocas formas (tablas, gráficos, medias o medianas) | Para ambos |
| **Persuasión y toma de decisiones** | Respaldar un argumento con evidencia concreta | Para quien decide |
| **Identificar problemas y oportunidades** | Detectar anomalías o patrones emergentes | Para el negocio |

**Explorar ≠ comunicar.** El gráfico que usas para entender los datos casi nunca es el que presentas.

![Explorar vs comunicar](../img/explorar_vs_comunicar.png)

*Figura 1. Mismas ventas por ciudad (datos inventados). A la izquierda, un panel por ciudad para explorar; a la derecha, barras ordenadas con un solo mensaje para presentar.*

### La parte "motivadora" de la guía

La guía dedica una parte a la **presentación motivadora**: captar y mantener la atención, facilitar la comprensión, fomentar la creatividad, generar conexión emocional, impulsar la acción y determinar su efectividad. Es válido, pero habla más de **habilidades de presentación** que de propiedades técnicas del gráfico. No la mezcles con las siete características.

---

## 5. Resultados y tipo de gráfico

| Quieres mostrar… | Gráfico típico | Nota |
|---|---|---|
| **Patrones y tendencias** en el tiempo | Líneas | Un patrón sugiere hipótesis, no prueba causalidad |
| **Comparaciones** entre grupos | Barras (agrupadas) | Eje desde 0 |
| **Distribuciones y frecuencias** | Histograma, boxplot, densidad | Muestran forma y dispersión |
| **Relaciones** entre variables | Dispersión | Revisa correlación vs causalidad |
| **Anomalías** y atípicos | Boxplot, dispersión | Pueden ser error o evento real |
| **Resumen y síntesis** | Tabla, medias o medianas | La mediana resiste atípicos |

*(Tabla elaborada a partir de los ejemplos de la guía; la columna "Nota" es apoyo propio.)*

---

## 6. Complementos *(no son material oficial)*

### 6.1 Percepción gráfica: Cleveland y McGill (1984)

Cleveland y McGill probaron con qué precisión la gente lee una cantidad según cómo esté codificada: **posición, longitud, ángulo o área**. El resultado conocido es que posición y longitud sobre una escala común se leen con más exactitud que ángulo y área. Por eso **las barras comparan mejor que el pastel**.

> El orden de precisión (posición > longitud > ángulo > área) lo cito de lo que dice la literatura sobre ese estudio; no lo leí directamente en el artículo.

![Barras vs pastel](../img/barras_vs_pastel.png)

*Figura 2. Cinco porciones parecidas (datos inventados): en barras, A > B se lee de inmediato; en pastel hay que adivinar ángulos.*

El pastel es aceptable con **2–4 porciones**, diferencias grandes y mensaje "parte de un todo" (por ejemplo, "el 70 % de los pedidos viene de la app").

### 6.2 Interactividad: Shneiderman (1996)

El "mantra de la búsqueda visual de información": **overview first, zoom and filter, then details-on-demand** (primero una vista general; luego acercar y filtrar; y detalles bajo demanda). Es lo que haces en un tablero: página de resumen → segmentadores → *drill-through* o tooltip.

### 6.3 Cinco cualidades: Cairo (2016)

Cairo resume la calidad de una visualización en cinco cualidades: **veraz, funcional, bella, reveladora (*insightful*) e iluminadora (*enlightening*)**. Se corresponden con la guía: veraz ↔ precisión; funcional ↔ claridad y sencillez; bella ↔ estética.

---

## 7. Código Python (probado)

`codigo/explorar_vs_comunicar.py` genera las dos figuras (matplotlib, **datos inventados**). Idea clave de la primera:

```python
# EXPLORAR: un panel por ciudad (small multiples)
for i, (ciudad, y) in enumerate(series.items()):
    ax = fig.add_subplot(gs[i // 3, i % 3])
    ax.plot(meses, y)

# COMUNICAR: barras ordenadas, una sola resaltada, título con la conclusión
orden = sorted(total, key=total.get)
colores = [AZUL if c == "Ciudad A" else GRIS for c in orden]
ax.barh(orden, [total[c] for c in orden], color=colores)
ax.set_title(f"La Ciudad A concentra el {pct:.0f} % de las ventas")
```

Con los datos inventados, la Ciudad A concentra el **36 %** de las ventas (total ≈ 15.733). Es un número de ejemplo, no un dato real.

---

## 🗺️ Way of Work — Elegir el gráfico según el objetivo y el mensaje

Checklist para decidir **qué gráfico hacer** antes de abrir la herramienta.

| Paso | Pregunta | Decisión |
|---|---|---|
| 1. Objetivo | ¿Exploro (para mí) o comunico (para otros)? | Explorar → interactivo y denso; comunicar → una idea |
| 2. Audiencia y decisión | ¿Quién lo ve y qué decide con él? | Define el nivel de detalle |
| 3. Mensaje | ¿Cuál es la conclusión en una frase? | Será el título |
| 4. Tipo de resultado | ¿Tendencia, comparación, distribución, relación o anomalía? | Elige el gráfico (tabla de la sección 5) |
| 5. Precisión | ¿Escala y ejes fieles? ¿Eje desde 0 si son barras? | Sin truncar para exagerar |
| 6. Sencillez y relevancia | ¿Qué sobra? Dejo una serie resaltada y el resto en gris | Quitar chartjunk |
| 7. Interactividad y contexto | ¿Necesita filtros? ¿Meta, promedio o periodo de comparación? | Resumen → filtro → detalle (Shneiderman) |

**Aviso:** si el gráfico es para imprimir o para una lámina, no dependas de la interactividad.

---

## 8. Precauciones sobre la guía

- **Persuadir ≠ distorsionar.** La guía habla de "influir en las opiniones". Es legítimo con evidencia fiel; choca con la **precisión** si recortas el eje o eliges solo el periodo que te favorece.
- **"Revelar relaciones causales":** la guía dice que los patrones ayudan a identificar posibles relaciones causales. Un patrón sugiere una **hipótesis**, no prueba causalidad.
- **Pastel para comparar categorías:** la guía lo menciona entre los gráficos; funciona con pocas porciones, pero para comparar las barras son más precisas.
- **Más interactividad no es mejor:** depende del objetivo y del medio.
- **La parte motivadora** (sección 4) es de presentación, no del gráfico.

## 9. Conexiones con lo ya estudiado

- **UD1 (Viz):** Tufte (claridad, precisión, eficiencia) y el chartjunk son la base de **sencillez** y **precisión**. El eje truncado vs desde cero ya se vio en `eje_truncado_vs_cero.png`.
- **R, UD2 (T4):** un intervalo de confianza dibujado como banda o barra de error es una forma honesta de mostrar incertidumbre, y complementa la **precisión**.
- **ADME (T2):** histogramas, boxplots y dispersión ya se usaron para describir distribuciones y relaciones; aquí se eligen según el mensaje.

## 10. Actividad de la unidad

La guía incluye una actividad de **relacionar dos columnas** (conceptos y definiciones) que corresponde a la autoevaluación del campus. Los conceptos para hacerla están en las secciones 3 (características), 4 (objetivos) y 5 (resultados). La resuelvo yo mismo en el campus, no se incluye aquí.

---

## 11. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *Ventas por ciudad en 12 meses: ¿qué gráfico para explorar y cuál para presentar?* Explorar: líneas múltiples con filtros o *small multiples* (pesan interactividad y relevancia para el análisis). Presentar: barras ordenadas con las 5 ciudades principales, la mejor resaltada y un título con la conclusión (pesan claridad, sencillez, relevancia y contexto/narrativa). Cambia el objetivo, no las características.
2. *"Empiezo el eje Y en 90 para que la diferencia se vea grande."* Se rompe la **precisión**: el eje truncado exagera una diferencia pequeña. Con barras el eje debe empezar en 0 (la altura *es* el valor). Si la diferencia es pequeña, que la diga el título y los números, o usa puntos/líneas avisando que el eje no parte de 0.
3. *¿Por qué las barras comunican mejor que el pastel?* En barras comparas posición/longitud sobre una escala común (lo que el ojo lee mejor); en el pastel comparas ángulos y áreas, que se juzgan peor, sobre todo con porciones parecidas. El pastel sirve con 2–4 porciones y diferencias grandes ("parte de un todo").

## 🧠 Lo que debes recordar

- Siete características: claridad, sencillez, relevancia, precisión, contexto/narrativa, interactividad, estética.
- Objetivos: explorar, comunicar, resumir, persuadir, detectar problemas y oportunidades.
- **Explorar ≠ comunicar:** distinto objetivo, distinto gráfico.
- Mensaje → gráfico: tendencia → líneas; comparación → barras; distribución → histograma/boxplot; relación → dispersión.
- Persuadir sí, distorsionar no. Un patrón no es causalidad.
- Interactividad con el mantra: resumen → filtro → detalle.

## Referencias (APA 7)

Cairo, A. (2016). *The truthful art: Data, charts, and maps for communication*. New Riders.

Cleveland, W. S., y McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *Journal of the American Statistical Association, 79*(387), 531–554.

Shneiderman, B. (1996). The eyes have it: A task by data type taxonomy for information visualizations. En *Proceedings of the IEEE Symposium on Visual Languages* (pp. 336–343). IEEE.

Tufte, E. R. (1983). *The visual display of quantitative information*. Graphics Press.

> Los títulos de la bibliografía de artículos de la asignatura no se leyeron con claridad en el PDF **[verificar]**. Para Nussbaumer (2017), *Storytelling con datos* (ANAYA Multimedia), ver la bibliografía oficial de la unidad 1.
