# UD01 · Conceptos generales — Presentación y Visualización de Datos (T4)

> **Fuente:** guía académica "Unidad 1 – Conceptos generales" (LMS UDaVinci, 12 pp.), el documento de Recursos y la Bibliografía de la asignatura. El texto del PDF se extrajo con partes mezcladas; lo que no se leyó con claridad está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en 3 bloques, con preguntas de comprensión (resumen en la sección 12). Semana 1: solo autoevaluación de la unidad.
> **Código:** el script `codigo/chartjunk_vs_claro.py` se **ejecutó** y generó las dos figuras de este notebook (con **datos inventados**, solo para ilustrar).
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.

---

## 1. Resumen ejecutivo

- **Decidir con datos** reduce la incertidumbre: la guía cita a Shannon ("la información es la resolución de la incertidumbre"). Cadena: **dato** (sin procesar) → **información** (organizada, con significado) → **decisión**.
- **Visualizar datos** = representarlos gráficamente para **explorar, analizar y comunicar**.
- **Edward Tufte** (*The Visual Display of Quantitative Information*, 1983) define la **excelencia gráfica**: comunicar ideas complejas con **claridad, precisión y eficiencia**: la mayor cantidad de ideas, en el menor tiempo, con la mínima tinta y en el menor espacio. Casi siempre es **multivariada** y exige **decir la verdad** sobre los datos. **Chartjunk** = decoración que no aporta información.
- **Minard** (mapa de la campaña de Napoleón en Rusia, 1812-1813) es el ejemplo clásico de excelencia multivariada: 6 variables en un solo gráfico.
- **Friendly** organiza la historia de la visualización por épocas, desde mapas y diagramas anteriores al siglo XVII hasta la era digital; la evolución nace de **problemas concretos + metodologías (estadística) + tecnología (computadores)**.
- **El poder de los datos:** empresas, ciencia y gobierno los usan para decidir; el reto es la **privacidad, la seguridad y el uso ético**.
- **Glosario clave:** datos, base de datos, calidad de los datos, análisis de datos, análisis de texto, modelado de predicción, toma de decisiones guiada por datos, seguridad de los datos.
- **Big Data:** método y técnica para recopilar, gestionar y analizar volúmenes enormes (estructurados o no) que los métodos tradicionales no manejan; el reto es **darles sentido**, no solo guardarlos.
- **Calidad primero:** un gráfico impecable sobre datos incorrectos engaña mejor.

## 2. Ruta de estudio

1. Por qué visualizar: dato, información y decisión
2. Tufte: excelencia gráfica y chartjunk
3. Historia: Minard y Friendly
4. El poder de los datos y sus desafíos
5. Glosario y Big Data
6. Código Python + Way of Work + autoevaluación

## 📌 Aplicación profesional

Esta unidad es el **criterio de calidad** de todo lo que harás después (dashboards, informes, presentaciones):

- **Antes de graficar:** ¿qué decisión apoya este visual? ¿los datos son confiables?
- **Al diseñar:** un visual por pregunta; quitar lo que no informa (chartjunk); no distorsionar escalas.
- **Al presentar:** título que diga la conclusión; ordenar; etiquetar directo.
- **En una clínica veterinaria** o una **plataforma de domicilios**, la diferencia es entre una gerencia que "lee" el tablero en segundos y una que tiene que descifrarlo.

---

## 3. Por qué visualizar: dato → información → decisión

🟢 **En palabras simples:** decidir con intuición es caro. Los datos reducen la incertidumbre, y un buen gráfico hace que esa reducción se vea en segundos. El ejemplo de la guía: una empresa de productos veterinarios, en vez de ofertar a ciegas, identifica con datos qué hogares tienen mascotas y dirige ahí sus campañas.

🔵 **Definición técnica:**

| Término | Idea |
|---|---|
| **Dato** | valor sin procesar ni organizar (por ejemplo, 3.500 en una celda) |
| **Información** | dato organizado con contexto y significado ("las ventas de octubre fueron 3.500 unidades, 12 % menos que en septiembre") |
| **Decisión guiada por datos** | decidir con base en el análisis y no solo en la intuición |
| **Visualización de datos** | representación gráfica de los datos para explorar, analizar y comunicar |

💡 **Ejemplo:** la misma serie de ventas mensuales. Una tabla de 12 números obliga a comparar de memoria; un gráfico de línea muestra tendencia y picos al instante.

🔎 **En un proyecto real:** el dashboard es el último eslabón de una cadena que empieza en la fuente de datos (Snowflake), pasa por limpieza, modelo y medidas (DAX), y termina en un visual. Si cualquier eslabón falla, el visual lo hereda.

⚠️ **Error común:** confundir "se ve bonito" con "comunica bien".

---

## 4. Tufte: excelencia gráfica y chartjunk

Edward Tufte, profesor de la Universidad de Yale, publicó en 1983 *The Visual Display of Quantitative Information*, donde repasa el uso de mapas, series temporales y su combinación (lo que llama **narrativas espaciotemporales**) y critica las visualizaciones que no aportan datos.

**Excelencia gráfica** según la guía:

| Característica | Qué significa |
|---|---|
| Claridad, precisión y eficiencia | comunicar ideas complejas sin ruido |
| Máximas ideas, mínimo tiempo y espacio | con la **mínima tinta** posible |
| **Multivariada** | casi nunca depende de una sola variable |
| **Veracidad** | contar la verdad sobre los datos (la guía advierte del uso manipulador en visualizaciones políticas) |

**Chartjunk** (en la guía, "diagrama basura"): elementos decorativos que no aportan información: efectos 3D, sombras, fondos, colores chillones, cuadrículas pesadas.

*(complemento)* En el mismo libro Tufte formaliza dos medidas: la **razón datos-tinta** (*data-ink ratio*: proporción de la tinta que representa datos) y el **factor de mentira** (*lie factor*: cuánto exagera el gráfico un efecto respecto a los datos). La guía no las desarrolla; verifica la definición exacta en el libro antes de citarlas.

💡 **Ejemplo (Figura 1):** los mismos datos inventados de 9 categorías. A la izquierda, un pastel con explosión, sombra y colores chillones: es difícil saber si B es mayor que A. A la derecha, barras horizontales **ordenadas**, un solo color y valores a la vista: la comparación es inmediata.

![Chartjunk vs gráfico claro](../img/chartjunk_vs_claro.png)

💡 **Ejemplo (Figura 2):** "decir la verdad" también depende del eje. Con el mismo dato (96, 98, 100, una variación real de ~4 %), un eje truncado (95-101) parece un salto enorme; desde cero se ve la variación real.

![Eje truncado vs desde cero](../img/eje_truncado_vs_cero.png)

⚠️ **Errores comunes:** decorar en vez de comunicar; usar pasteles con muchas categorías; truncar el eje de barras para exagerar una diferencia (ver Figura 2).

---

## 5. Historia de la visualización

### 5.1 Minard y Tufte

Charles Minard dibujó el mapa de las pérdidas del ejército francés en la campaña de Napoleón en Rusia (1812-1813), publicado en 1869. Es un mapa de flujo que combina en un solo gráfico **seis variables**: tamaño del ejército (el ancho de la banda), ubicación en dos dimensiones, dirección de la marcha, fechas y temperatura durante la retirada. El ejército pasa de unos 422.000 hombres a unos 10.000 (Friendly, 2002). Tufte lo considera posiblemente el mejor gráfico estadístico jamás dibujado.

🔵 Por eso es el ejemplo de **excelencia multivariada**: mucha información, poca tinta, sin decoración y veraz.

### 5.2 Friendly: una historia por épocas

Michael Friendly escribió *A brief history of data visualization* (preprint de 2006 en el *Handbook of Computational Statistics: Data Visualization*), lectura recomendada por la guía. Impulsa también el sitio web **DataVis** (datavis.ca), con artículos, libros y software. Las épocas y fechas siguientes se **confirmaron contra el texto de Friendly**:

| Época | Idea clave |
|---|---|
| Antes del siglo XVII | primeros mapas y diagramas |
| 1600-1699 | medición y teoría |
| 1700-1799 | nuevas formas gráficas |
| 1800-1850 | comienzos de los gráficos modernos |
| **1850-1900** | **la edad de oro de los gráficos estadísticos** |
| 1900-1950 | los "años oscuros modernos" (menos innovación) |
| 1950-1975 | renacimiento de la visualización |
| **1975-hoy** | visualización de alta dimensión, **interactiva y dinámica** |

**Hitos que menciona la guía, con sus fechas según Friendly:**

- **Siglo XIX:** industrialización, Estados que recopilan datos y formalización de la estadística impulsan el uso de gráficos y atlas.
- **Atlas estadísticos de EE. UU.:** el del Noveno Censo (producido en 1872-1874) y los posteriores a cada censo.
- **Albums de Statistique Graphique:** publicados anualmente de **1879 a 1897** por el ministerio francés de obras públicas (bajo la dirección de Émile Cheysson); se discontinuaron por su **alto costo de producción**.
- **Francis Galton:** trabajo meteorológico desde 1861 (*Meteorographica*, 1863) y, en **1886**, los elipses normales bivariados y las líneas de regresión, el paso que enlaza la visualización con la **correlación**.
- **Computadores:** el procesamiento de datos estadísticos con **FORTRAN** (1957, primer lenguaje de alto nivel) y los computadores centrales de las universidades a finales de los años 60 permitieron automatizar cálculos y construir gráficos por programa. Los sistemas interactivos tempranos incluyen APL y **S** (el lenguaje del que deriva R; ver la [UD01 de Lenguaje R](../../T4-Lenguaje-R/notebooks/UD01-R-Herramienta-Big-Data.md)).

🔵 **Conclusión de Friendly (según la guía):** la visualización evolucionó por **necesidades concretas** (querer ver fenómenos y relaciones de forma distinta) más el desarrollo de **metodologías** (análisis estadístico) y **tecnologías** (computadores). La guía añade que una revisión actual incluiría un apartado sobre el **boom reciente**: datos masivos y visualizaciones dinámicas en la web.

🔎 **En un proyecto real:** tu trayectoria repite la historia: del Excel estático a Power BI interactivo y, de ahí, a visualizaciones en la web conectadas a datos en vivo. Cambió la herramienta; el criterio de Tufte sigue igual.

⚠️ **Errores comunes:** creer que la visualización nació con las herramientas actuales; pensar que la tecnología la impulsó sola (hace falta un problema y un método).

---

## 6. El poder de los datos y sus desafíos

| Ámbito | Para qué se usan los datos |
|---|---|
| **Empresarial** | entender clientes, optimizar procesos, obtener ventaja competitiva, decisiones informadas |
| **Científico** | probar hipótesis, validar teorías, descubrir patrones y correlaciones |
| **Gubernamental** | entender las necesidades de la población, evaluar políticas, decisiones basadas en evidencia |

**Desafíos:** privacidad y seguridad de la información personal; uso **ético y responsable**; evitar el uso indebido o la **discriminación basada en datos**.

💡 **Ejemplos:** una plataforma de domicilios analiza el comportamiento de sus clientes para decidir a quién dirigir una campaña; un equipo de investigación busca correlaciones en datos experimentales; una autoridad de salud decide dónde ubicar nuevos centros y evalúa si una política funcionó.

---

## 7. Glosario de la unidad

La actividad de la guía consiste en **relacionar** estos 8 conceptos con sus definiciones (se resuelve en el campus). Resumen para estudiarlos:

| Concepto | Idea clave |
|---|---|
| **Datos** | información sin procesar ni organizar, manipulable digitalmente para representar condiciones, objetos o ideas |
| **Base de datos** | conjunto grande y estructurado de datos digitales, organizado para buscar, acceder y actualizar rápido |
| **Calidad de los datos** | métrica del valor de los datos para el usuario: fiabilidad, eficiencia y mérito para decidir, planificar y operar |
| **Análisis de datos** | examinar datos para extraer información útil, descubrir patrones y correlaciones |
| **Análisis de texto** | aplicar técnicas lingüísticas y de aprendizaje automático al texto para derivar significado |
| **Modelado de predicción** | construir un modelo que prediga una tendencia, un comportamiento o un resultado, comparando eventos actuales con pasados |
| **Toma de decisiones guiada por datos** | decidir con base en el análisis de los datos, no solo en la intuición |
| **Seguridad de los datos** | proteger los datos contra acceso no autorizado, uso indebido o destrucción |

💡 **Cómo se conectan** (cadena de valor): ventas registradas (**datos**) en una **base de datos** → si hay duplicados o fechas erróneas, falla la **calidad** → con datos limpios se hace **análisis** y un **modelo de predicción** de demanda → la gerencia ajusta el inventario (**decisión guiada por datos**) → todo el recorrido bajo **seguridad** de la información.

⚠️ **Error común:** mezclar **datos** con **información** (los datos son crudos; la información ya tiene significado).

---

## 8. Big Data

🔵 Según el recuadro "Recuerda" de la guía, **Big Data** es un método y una técnica para recuperar, recopilar, gestionar y analizar un volumen enorme de información (estructurada o no) que los métodos tradicionales y las hojas de cálculo no pueden manejar. Hoy es clave para que una organización aproveche el potencial de la información que posee.

🟢 **El reto no es solo el volumen:** es **darle sentido**: detectar tendencias, patrones y comportamientos y entender cómo interactúan, por ejemplo, los clientes con los productos o servicios.

🔎 **Conexión con otras asignaturas:** el procesamiento distribuido (Hadoop, MapReduce) que viste en [Lenguaje R, UD01](../../T4-Lenguaje-R/notebooks/UD01-R-Herramienta-Big-Data.md) es **cómo se procesa** ese volumen; la visualización es **cómo se comunica**. Las características del Big Data (las "Vs") están en [T1 · Big Data, UD11-12](../../T1-BigData-Datos-Masivos/notebooks/UD11-12-7Vs-Fuentes.md).

---

## 9. Código Python (probado)

El script completo está en [`codigo/chartjunk_vs_claro.py`](../codigo/chartjunk_vs_claro.py); estos son los fragmentos clave:

```python
import numpy as np
import matplotlib.pyplot as plt

categorias = ["Cat A", "Cat B", "Cat C", "Cat D", "Cat E",
              "Cat F", "Cat G", "Cat H", "Cat I"]
ventas = np.array([22, 19, 17, 13, 10, 8, 5, 4, 2])   # datos inventados

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Con chartjunk: pastel con 9 porciones, explosión, sombra y colores chillones
ax1.pie(ventas, labels=categorias, explode=[0.08]*9, shadow=True,
        colors=plt.cm.gist_rainbow(np.linspace(0, 1, 9)), autopct="%1.0f%%")

# Claro: barras horizontales ordenadas, un solo color, valores a la vista
orden = np.argsort(ventas)
ax2.barh(np.array(categorias)[orden], ventas[orden], color="#4C6A92")
for y, v in enumerate(ventas[orden]):
    ax2.text(v + 0.3, y, str(v), va="center")

# Eje truncado vs desde cero
ax_a.bar(["Ene", "Feb", "Mar"], [96, 98, 100]); ax_a.set_ylim(95, 101)  # exagera
ax_b.bar(["Ene", "Feb", "Mar"], [96, 98, 100]); ax_b.set_ylim(0, 110)   # honesto
```

**Resultado al ejecutarlo:** el script generó `img/chartjunk_vs_claro.png` e `img/eje_truncado_vs_cero.png` (Figuras 1 y 2 de la sección 4).

**Lectura:** el pastel obliga a comparar ángulos y colores; las barras ordenadas permiten leer el ranking de un vistazo. Con el eje truncado una variación de ~4 % parece enorme. Los dos casos ilustran los principios de claridad y veracidad.

---

## 🗺️ Way of Work — Revisar un gráfico antes de publicarlo

Síntesis propia a partir de la guía y de Tufte (1983); es un checklist práctico, no un procedimiento oficial de la guía.

| # | Paso | Pregunta de control |
|---|---|---|
| 1 | **Decisión** | ¿Qué decisión o pregunta apoya este visual? Si no hay, ¿para qué está? |
| 2 | **Datos y calidad** | ¿Las cifras están verificadas (duplicados, fechas, nulos)? Un buen gráfico no corrige datos malos |
| 3 | **Tipo de gráfico** | ¿Se ajusta a la variable y a la tarea (comparar, ver distribución, relacionar, ver proporciones, ubicar en el mapa)? |
| 4 | **Ejes honestos** | ¿Las barras parten de cero? ¿Las escalas son comparables? ¿Hay algo que exagere o esconda una diferencia? |
| 5 | **Quitar chartjunk** | ¿Se pierde información si elimino 3D, sombras, fondos o cuadrículas pesadas? Si no, se va |
| 6 | **Ordenar y etiquetar** | ¿Está ordenado? ¿Se leen los valores sin buscar una leyenda? |
| 7 | **Título y fuente** | ¿El título dice la conclusión? ¿Está la fuente y el periodo? |

**Ejemplo ilustrativo (clínica veterinaria):** un tablero de citas por especie con un pastel 3D de 9 especies → paso 3: se cambia por barras horizontales ordenadas; paso 5: sin 3D ni sombras; paso 7: título "Perros y gatos concentran el 70 % de las citas" (con el dato real), con la fuente y el periodo.

---

## 10. ¿Qué gráfico para qué? (apoyo a partir de los Recursos)

Los Recursos de la unidad incluyen material sobre estos tipos de gráficos; este resumen conecta cada uno con su uso típico *(los usos son conocimiento general; los títulos de los Recursos están en la sección de referencias)*:

| Gráfico | Para qué sirve | Cuidado |
|---|---|---|
| Barras | comparar categorías | ordenar; eje desde cero |
| Histograma | distribución de una variable numérica | el ancho de los intervalos cambia la forma |
| Diagrama de cajas (boxplot) | mediana, cuartiles y atípicos; comparar grupos | no muestra la forma exacta de la distribución |
| Dispersión | relación entre dos variables numéricas | correlación ≠ causalidad |
| Burbujas | tres variables (ejes + tamaño) | no abusar del tamaño ni de las burbujas |
| Circular (pastel) | proporciones de pocas categorías | los Recursos alertan de la **manipulación visual** en gráficos circulares; evitar con muchas categorías |
| Bullet chart | comparar un valor con una meta | requiere definir bien la meta |
| Mapa de densidad / de burbujas | concentración geográfica | depende de datos con ubicación |

---

## 11. Conexiones con lo ya estudiado

- **Con Lenguaje R (UD01):** `hist`, `boxplot`, `barplot` y `plot` son las herramientas para aplicar estos criterios; `summary()` y `boxplot()` son la primera revisión de calidad de los datos.
- **Con Estadística (T2):** los gráficos de [Estadística Descriptiva](../../T2-Analisis-Datos-Metodos-Estadisticos/notebooks/UD01-Estadistica-Descriptiva.md) se interpretan con el criterio de esta unidad.
- **Con Big Data (T1):** el volumen exige procesamiento distribuido; la visualización comunica el resultado.

## 12. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

**Bloque 1 (por qué visualizar, Tufte)**
1. Dato vs información → dato crudo (3.500) vs dato con contexto y significado.
2. Excelencia gráfica → comunicar ideas complejas con claridad, precisión y eficiencia; mayor cantidad de ideas, menor tiempo, mínima tinta; multivariada y veraz.
3. Chartjunk y el pastel 3D de 9 categorías → decoración sin información; reemplazar por barras horizontales ordenadas.

**Bloque 2 (historia)**
1. ¿Por qué Minard es excelencia? → varias variables a la vez, mínima tinta, sin decoración, veraz.
2. Factores de la evolución según Friendly → necesidades concretas, metodologías (estadística) y tecnologías (computadores).
3. Qué agregaría hoy una versión actualizada → el boom reciente por datos masivos y visualizaciones dinámicas en la web.

**Bloque 3 (poder de los datos y Big Data)**
1. Un uso por ámbito → empresarial (clientes/procesos), científico (hipótesis/correlaciones), gubernamental (políticas/evidencia).
2. Reto del Big Data → no es solo el volumen, sino darle sentido; las hojas de cálculo se quedan cortas (se requiere procesamiento distribuido y métodos para hallar patrones).
3. Dashboard impecable con datos malos → engaña con buena presentación; primero la calidad (Tufte: decir la verdad).

## 🧠 Lo que debes recordar

1. **Dato → información → decisión:** la información reduce la incertidumbre.
2. Visualizar sirve para **explorar, analizar y comunicar**.
3. **Tufte:** excelencia = claridad, precisión y eficiencia con **mínima tinta**; es multivariada y **veraz**. **Chartjunk** = decoración sin información.
4. **Minard (1812-1813, mapa de 1869)** = ejemplo clásico de excelencia multivariada (6 variables).
5. **Friendly:** la visualización evoluciona por problema concreto + estadística + computadores; edad de oro 1850-1900; era interactiva desde 1975.
6. Los datos impulsan decisiones en empresas, ciencia y gobierno, con retos de **privacidad, seguridad y ética**.
7. **Big Data:** el valor está en darle sentido al volumen, no en tenerlo.
8. Cadena de valor: datos → base de datos → calidad → análisis → predicción → decisión, con seguridad en todo el recorrido.
9. **Calidad primero:** un gráfico impecable sobre datos malos engaña mejor.
10. Barras ordenadas y desde cero; pastel solo con pocas categorías.

## Referencias (APA 6 — confirmar en el campus la edición exigida para las entregas)

**Bibliografía oficial de la unidad** (consultar para ampliar):

Nussbaumer, C. (2017). *Storytelling con datos. Visualización de datos para profesionales*. ANAYA MULTIMEDIA.

*Los artículos de la lista de la Bibliografía del campus salieron ilegibles al extraer el PDF; pendiente completar con la lista legible. [verificar]*

**Recursos de la unidad** (títulos tal como aparecen en el campus, entre otros): "Introducción a la visualización de datos", "Mejores Prácticas de Visualización de Datos", "La importancia de la visualización de los datos", "Resumen TED David McCandless: La belleza de la visualización de datos", "¿Qué es Visualización de Datos?", "Guía de visualización de datos", "Guía para la presentación de gráficos estadísticos", "Tipos de gráficos estadísticos", "Diagrama de dispersión", "¿Qué es un histograma?".

**Complementos verificados** *(no son material oficial)*:

Friendly, M. (2002). Visions and re-visions of Charles Joseph Minard. *Journal of Educational and Behavioral Statistics, 27*(1), 31–52.

Friendly, M. (2006). A brief history of data visualization. In C. Chen, W. Härdle, & A. Unwin (Eds.), *Handbook of computational statistics: Data visualization* (Vol. III). Heidelberg, Alemania: Springer-Verlag. Recuperado de http://datavis.ca/papers/hbook.pdf *(versión preprint, la que cita la guía; el año y las páginas de la versión finalmente publicada por Springer varían según la fuente: verificar antes de citarla en una entrega).*

Tufte, E. R. (1983). *The visual display of quantitative information*. Cheshire, CT: Graphics Press.
