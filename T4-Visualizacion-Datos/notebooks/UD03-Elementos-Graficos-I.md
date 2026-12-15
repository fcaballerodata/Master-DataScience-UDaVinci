# UD03 · Elementos gráficos I — Presentación y Visualización de Datos (T4)

> **Fuente:** guía académica "Unidad 3 – Elementos gráficos I" (LMS UDaVinci, 9 pp.). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son de la asignatura, no de la unidad). El texto del PDF se extrajo con partes mezcladas; lo que no se leyó con claridad está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión (resumen en la sección 9). Semana 3: sin foro ni actividad práctica.
> **Fuente de la guía:** el contenido sigue de cerca la página de IBM *What is data visualization?*, que la unidad cita. Si usas esas ideas en una entrega, cita a IBM.
> **Código:** el script `codigo/anscombe_y_apiladas.py` se **ejecutó** y generó las dos figuras (Anscombe con los datos publicados; las áreas apiladas con **datos inventados**). El código R de esta unidad **no se ejecutó**: córrelo en RStudio.
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.

---

## 1. Resumen ejecutivo

- **Visualización de datos:** representar datos mediante gráficos comunes (diagramas, gráficos, infografías, incluso animaciones) para entender y comunicar información.
- **Para qué sirve (guía):** generar ideas (lluvias de ideas, *Design Thinking*), descubrir patrones y tendencias, y explicar ideas a la gerencia.
- **Técnicas comunes:** **tablas**, **gráficos circulares y de barras apiladas** (partes de un todo), **líneas y áreas** (cambio en el tiempo), **dispersión** (relación de dos variables) y **burbujas** (tres variables).
- **Cierre de la guía:** visualizar bien es un equilibrio entre **forma y función**; no es decorar un gráfico.
- **Complementos:** Few (2012) para elegir entre tabla y gráfico; Cleveland y McGill (1984) para explicar por qué las barras comparan mejor que el pastel; Anscombe (1973) para mostrar por qué hay que graficar antes de resumir.

## 2. Ruta de estudio

1. Qué es y para qué sirve la visualización
2. Tablas
3. Circulares y barras apiladas
4. Líneas y áreas
5. Dispersión y burbujas
6. Complementos: Few, Cleveland y McGill, Anscombe
7. Elegir según la pregunta + Way of Work
8. Precauciones sobre la guía y autoevaluación

## 📌 Aplicación profesional

Esta unidad es el **catálogo de piezas** con el que armas un tablero. Cada elemento tiene un visual equivalente en Power BI:

| Elemento | Visual en Power BI |
|---|---|
| Tabla | Tabla / Matriz |
| Barras, barras apiladas | Barras agrupadas / apiladas |
| Circular | Gráfico circular o de anillos |
| Líneas, áreas | Líneas, áreas, áreas apiladas |
| Dispersión, burbujas | Dispersión (el campo **Tamaño** la convierte en burbujas) |

- **Plataforma de domicilios:** líneas para pedidos por mes; barras ordenadas para ventas por ciudad; dispersión de tiempo de entrega contra calificación; tabla para el valor exacto por zona.
- **Clínica veterinaria:** líneas para citas por mes; barras para los servicios más pedidos; dispersión del tiempo de espera contra satisfacción.

---

## 3. Qué es la visualización de datos y para qué sirve

🟢 **En palabras simples:** convertir números en imágenes para ver lo que en una tabla grande no se ve.

🔵 **Definición técnica:** la guía (siguiendo a IBM) la define como la representación de datos mediante gráficos comunes como gráficos, diagramas, infografías y animaciones.

**Usos que menciona la guía:**

| Uso | Idea |
|---|---|
| **Generar ideas** | Al inicio de un proyecto (lluvias de ideas, *Design Thinking*): visualizaciones sin pulir para alinear al equipo con el problema |
| **Descubrir patrones y tendencias** | Lo que hace el científico de datos al explorar |
| **Explicar a la gerencia** | Presentar ideas a los directivos (la guía cita un artículo de *Harvard Business Review*) **[verificar el título exacto]** |

La guía vuelve a Tufte (*The Visual Display of Quantitative Information*), visto en UD1.

---

## 4. Las técnicas comunes

### 4.1 Resumen

| Elemento | Qué muestra | Cuándo usarlo | Cuidado |
|---|---|---|---|
| **Tabla** | Filas y columnas para comparar variables | Valor **exacto**, pocos datos | Demasiadas filas abruman |
| **Barras** | Comparación entre categorías | Comparar grupos | Eje desde 0 (UD2) |
| **Circular / barras apiladas** | Partes de un todo; permiten comparar el tamaño de cada componente | Pocas partes y un total claro | Muchas porciones no se leen |
| **Líneas** | Cambio de una o más cantidades en el tiempo | Series de tiempo | Pocas series por gráfico |
| **Áreas** | Puntos unidos con segmentos; apilan variables y usan color para distinguirlas | Composición en el tiempo | Solo la serie de la base se compara bien |
| **Dispersión** | Relación entre dos variables (típica antes de una regresión) | Correlaciones, grupos, atípicos | Correlación no es causalidad |
| **Burbujas** | Tres variables: x, y y tamaño | Una tercera variable cuantitativa | El tamaño se percibe peor que la posición |

### 4.2 Tablas vs gráficos *(complemento)*

Regla práctica: **tabla** cuando importa el valor exacto o hay que consultar datos puntuales; **gráfico** cuando importa la forma (tendencia, comparación, relación). Few (2012) dedica su libro a diseñar bien ambos; su segunda edición añadió capítulos sobre usos erróneos de gráficos actuales, como los de dona, círculo, unidades y embudo.

### 4.3 Circulares y barras apiladas

🟢 Muestran cómo se reparte un total. El pastel sirve con **2–4 porciones** y diferencias grandes. Con más, o con porciones parecidas, pasa a **barras ordenadas**.

🔵 *(complemento)* Cleveland y McGill (1984) estudiaron qué tareas de percepción hacemos mejor: posición y longitud sobre una escala común se juzgan con más precisión que ángulo y área. Por eso las barras comparan mejor que el pastel. *(El orden de precisión lo cito de la literatura sobre ese estudio, no de una lectura directa del artículo.)*

### 4.4 Líneas y áreas

Las líneas muestran el cambio en el tiempo; las áreas apiladas añaden la **composición**. En el área apilada solo la serie de la base tiene línea de base común; las demás "flotan" y su variación se confunde con la de las de abajo.

![Líneas vs áreas apiladas](../img/lineas_vs_areas_apiladas.png)

*(Datos inventados, generados por `codigo/anscombe_y_apiladas.py`.)*

### 4.5 Dispersión y burbujas

La **dispersión** muestra si dos variables se relacionan (y es la antesala de la regresión de R, UD2). La **burbuja** añade una tercera variable con el tamaño. No usar tamaño si los valores son casi iguales, si hay muchos puntos que se tapan o si la tercera variable no aporta al mensaje: el área se lee peor que la posición.

---

## 5. Graficar antes de resumir: el cuarteto de Anscombe *(complemento)*

🟢 Cuatro conjuntos de datos con las mismas estadísticas pero formas muy distintas.

🔵 Anscombe (1973) construyó cuatro conjuntos de 11 pares (x, y). Verifiqué los valores en Python con los datos publicados:

| Conjunto | n | Media x | Media y | Var. y | r | Recta | R² |
|---|---|---|---|---|---|---|---|
| I | 11 | 9,0 | 7,5 | 4,13 | 0,816 | y = 3,0 + 0,5x | 0,667 |
| II | 11 | 9,0 | 7,5 | 4,13 | 0,816 | y = 3,0 + 0,5x | 0,666 |
| III | 11 | 9,0 | 7,5 | 4,12 | 0,816 | y = 3,0 + 0,5x | 0,666 |
| IV | 11 | 9,0 | 7,5 | 4,12 | 0,817 | y = 3,0 + 0,5x | 0,667 |

Al graficarlos: **I** es una relación lineal con ruido; **II** es una curva; **III** es una recta casi perfecta con un atípico que la desvía; **IV** tiene todos los x iguales salvo uno, y ese único punto decide la recta.

![Cuarteto de Anscombe](../img/anscombe.png)

En R viene incluido (`anscombe`). Código sin ejecutar aquí, para RStudio:

```r
par(mfrow = c(2, 2))
for (i in 1:4) {
  x <- anscombe[[paste0("x", i)]]
  y <- anscombe[[paste0("y", i)]]
  plot(x, y, main = paste("Conjunto", i), pch = 19)
  abline(lm(y ~ x))
}
```

**Lección para BI:** un `summary(lm)` bueno (UD2 de R) no prueba que el modelo sea adecuado. Antes de mostrar una correlación en un tablero, ponle un visual de dispersión.

---

## 🗺️ Way of Work — Graficar antes de resumir (dos variables)

Checklist para no presentar una correlación o una recta sin haber visto los datos.

| Paso | Qué hago | Con qué |
|---|---|---|
| 1. Pregunta | ¿Qué relación busco y para qué decisión? | — |
| 2. Dispersión | Grafico x contra y antes de calcular nada | Python: `plt.scatter` · R: `plot` · Power BI: visual Dispersión |
| 3. Revisar la forma | ¿Lineal, curva, grupos, atípicos, un solo punto que manda? | Mirar |
| 4. Resumir | Solo ahora, correlación y recta | `np.corrcoef`, `np.polyfit` · `cor`, `lm` |
| 5. Revisar atípicos | ¿Siguen los resultados sin ese punto? | Repetir sin el atípico |
| 6. Elegir el elemento final | Dispersión (relación), burbujas (+ una tercera variable), tabla (exactos) | Tabla de la sección 4.1 |
| 7. Comunicar | Título con la conclusión, ejes con unidades, fuente; sin atribuir causalidad | UD2 (características) |

**Aviso:** si el atípico cambia la conclusión, dilo; no lo borres en silencio.

---

## 6. Elegir el elemento según la pregunta

| Pregunta | Elemento |
|---|---|
| ¿Cuánto vendió cada ciudad? | Barras horizontales ordenadas |
| ¿Cómo evolucionaron los pedidos en 12 meses? | Líneas |
| ¿Cómo se compone el total por canal (2–4 canales)? | Barras apiladas o pastel |
| ¿Se relacionan el tiempo de entrega y la calificación? | Dispersión (con línea de tendencia) |
| ¿Y además influye el volumen de cada zona? | Burbujas (tamaño = volumen) |
| ¿Cuál fue el valor exacto por zona y mes? | Tabla o matriz |

## 7. Precauciones sobre la guía

- **Texto tomado de IBM:** conviene citar la fuente original, no solo la guía.
- **"Las líneas se usan con frecuencia en analítica predictiva":** vale para cualquier serie de tiempo, no solo para predicción.
- **Áreas apiladas:** solo la serie de la base se compara bien (sección 4.4).
- **Dispersión ≠ burbujas:** las burbujas añaden una tercera variable; no las uses si el tamaño no aporta.
- **Pastel con muchas porciones:** pasa a barras ordenadas.
- **Ejemplo de SPSS y títulos de algunas figuras** no se leyeron con claridad en el PDF **[verificar]**.

## 8. Conexiones con lo ya estudiado

- **UD1 y UD2 (Viz):** Tufte, chartjunk, eje desde 0 y la elección explorar vs comunicar se aplican a cada elemento de esta unidad.
- **R, UD2 (T4):** `lm` y `summary` son el resumen numérico de una dispersión; Anscombe muestra por qué hay que ver el gráfico.
- **ADME (T2):** correlación, regresión y distribuciones ya usadas como resumen; aquí se muestran con el elemento adecuado.

---

## 9. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *Ventas por ciudad en 12 meses: (a) comparar ciudades, (b) evolución mensual, (c) valor exacto por ciudad y mes.* (a) Barras horizontales ordenadas (se compara longitud sobre una base común). (b) Líneas, con pocas ciudades por gráfico. (c) Tabla o matriz, porque importa el número exacto.
2. *En Anscombe los cuatro conjuntos dan la misma recta y R².* Un `summary(lm)` bueno no prueba que el modelo sea adecuado: primero se grafica la dispersión y se revisan residuos y atípicos. En Power BI, acompañar cualquier correlación con un visual de dispersión.
3. *Dispersión vs burbujas.* La dispersión muestra dos variables (x, y); la burbuja añade una tercera con el tamaño. No conviene cuando los valores son casi iguales, hay muchos puntos que se tapan o la tercera variable no aporta al mensaje; el área se percibe peor que la posición.

## 🧠 Lo que debes recordar

- Elige el elemento por la **pregunta**: tabla (exacto), barras (comparar), líneas (tiempo), circular o apiladas (partes de un todo), dispersión (relación), burbujas (tres variables).
- La visualización sirve para generar ideas, descubrir patrones y explicar a la gerencia.
- Pastel solo con pocas porciones; las barras comparan mejor.
- **Grafica antes de resumir** (Anscombe: mismas estadísticas, gráficos distintos).
- Un buen gráfico equilibra forma y función.

## Referencias (APA 7)

Anscombe, F. J. (1973). Graphs in statistical analysis. *The American Statistician, 27*(1), 17–21. https://doi.org/10.1080/00031305.1973.10478966

Cleveland, W. S., y McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *Journal of the American Statistical Association, 79*(387), 531–554.

Few, S. (2012). *Show me the numbers: Designing tables and graphs to enlighten* (2.ª ed.). Analytics Press.

IBM. (s. f.). *What is data visualization?* https://www.ibm.com/think/topics/data-visualization

Tufte, E. R. (1983). *The visual display of quantitative information*. Graphics Press.

> Los títulos de la bibliografía de artículos de la asignatura no se leyeron con claridad en el PDF **[verificar]**.
