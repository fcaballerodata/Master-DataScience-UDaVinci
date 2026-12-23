# UD05 · Elementos gráficos III — Presentación y Visualización de Datos (T4)

> **Fuente:** guía académica "Unidad 5 – Elementos gráficos III" (LMS UDaVinci). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son de la asignatura, no de la unidad); el único recurso cercano al tema es "¿Qué son los mapas de densidad?". El texto del PDF se extrajo con partes mezcladas: lo que no se pudo reconstruir está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión (sección 10). Semana 5: con **Actividad Práctica 1** (ver [`actividades/Actividad-Practica-1-Visualizacion-de-Datos.md`](../actividades/Actividad-Practica-1-Visualizacion-de-Datos.md)); sin foro esta semana.
> **Código:** el script [`codigo/elementos_graficos_iii.py`](../codigo/elementos_graficos_iii.py) se **ejecutó** y generó las cuatro figuras (con **datos inventados**, solo para ilustrar) y verificó las cifras de los ejemplos.
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.

---

## 1. Resumen ejecutivo

- La unidad cubre cuatro gráficos alternativos: **mapa de calor**, **tabla de resaltado**, **diagrama de árbol** y **gráfico de velas**.
- **Idea central:** cada gráfico responde a una pregunta distinta. Primero se define la pregunta y después se elige el gráfico.
- **Mapa de calor y tabla de resaltado** usan el color para codificar el valor; la diferencia es si el **número sigue visible**.
- **"Diagrama de árbol"** mezcla tres cosas en la guía: árbol de probabilidad, árbol jerárquico y **treemap** (área = valor).
- **Gráfico de velas:** cada vela resume un periodo con cuatro valores (apertura, máximo, mínimo, cierre). Describe; no predice.
- **Complementos:** Wilkinson y Friendly (2009) para el origen del mapa de calor; Crameri et al. (2020) para la escala de color; Shneiderman (1992) para el treemap; Nison (2001) para las velas; Microsoft Learn para Power BI.
- **Imprecisiones de la guía:** oscuro = "bajo" es solo una convención; "diagrama de árbol" agrupa tres cosas distintas; la bibliografía lista a la autora de *Storytelling con datos* como "Nussbaumer, C." (sección 8).

## 2. Ruta de estudio

1. Mapa de calor
2. Tabla de resaltado
3. Diagrama de árbol (probabilidad, jerarquía y treemap)
4. Gráfico de velas
5. Elegir según la pregunta + Way of Work
6. Precauciones, Actividad Práctica 1 y autoevaluación

## 📌 Aplicación profesional

| Gráfico | Cómo se hace en Power BI | Ejemplo (plataforma de domicilios / clínica veterinaria) |
|---|---|---|
| Mapa de calor | Visual **Matriz** con formato condicional de color de fondo por escala (Microsoft, s. f.-b) | Pedidos por franja horaria y día; citas por hora y sede |
| Tabla de resaltado | Visual **Matriz** o **Tabla** con formato condicional por reglas o por escala (Microsoft, s. f.-b) | Cumplimiento del plazo por zona y semana |
| Treemap | Visual **nativo** de Power BI; color por formato condicional (Microsoft, s. f.-a) | Ventas por categoría, con el margen como color |
| Árbol de probabilidad | No es un visual nativo; se calcula con medidas DAX o en R/Python y se presenta como tabla o imagen | Reclamos según llegue a tiempo o tarde |
| Gráfico de velas | No recuerdo que venga como visual nativo en el panel estándar; suele ser un visual personalizado de AppSource o un gráfico externo **[verificar en tu versión]** | Precio diario de un insumo (apertura, máximo, mínimo, cierre) |

**Regla de oro en BI:** que el color tenga leyenda, que la escala se entienda sin explicación y que no dependa solo de rojo y verde.

---

## 3. Mapa de calor

🟢 **En palabras simples:** una cuadrícula donde el **color** dice cuánto vale cada celda. Se lee más rápido que una tabla de números.

🔵 **Definición técnica:**
- Es una matriz con dos ejes categóricos (o uno temporal) y una **variable de color** que codifica la magnitud.
- La guía dice que los colores oscuros suelen indicar actividad baja y los brillantes, alta. Es una **convención, no una regla**: su propio ejemplo usa rojo intenso para valor alto y gris para valor bajo. Hay que definir siempre la leyenda.
- Hay dos usos del término. El **mapa de calor matricial** (el de esta unidad) es una cuadrícula. El **mapa de calor geográfico** o de densidad muestra concentraciones sobre un mapa; se hace con herramientas SIG y aparece en los Recursos de la asignatura.
- *(Complemento)* El sombreado de matrices tiene más de un siglo. El *cluster heat map*, que además **ordena filas y columnas por similitud**, nace de varias técnicas estadísticas (Wilkinson y Friendly, 2009).
- **La escala de color es lo más delicado.** Las paletas tipo arcoíris deforman la percepción de los datos y son ilegibles para personas con daltonismo; se recomiendan escalas perceptualmente uniformes (Crameri et al., 2020).

![Mapa de calor: pedidos por franja y día](../img/mapa_calor_pedidos.png)

*(Datos inventados; generado por `codigo/elementos_graficos_iii.py`.)* **Lectura:** el pico es el sábado de 12 a 14 h (588 pedidos) y las mañanas son la franja más baja. **Decisión:** programar más repartidores en el almuerzo y en los fines de semana.

⚠️ **Cuidado:**
- Usa **un solo tono** (de claro a oscuro) y pon leyenda; evita el arcoíris.
- Con muchas filas y columnas, ordénalas con criterio (por valor o por similitud); un orden alfabético esconde el patrón.
- Si hace falta el valor exacto, escribe el número en la celda o usa una tabla de resaltado.

## 4. Tabla de resaltado

🟢 **En palabras simples:** una tabla normal con números, a la que le pones color de fondo según el valor. Conservas los números y ganas el patrón visual.

🔵 **Definición técnica:**
- Es una tabla de filas × columnas (alumnos × materias en el ejemplo de la guía) con **formato condicional**: color de fondo, negrita, íconos o tamaño.
- **Diferencia clave con el mapa de calor:** aquí el número **sigue visible**. La tabla de resaltado sirve para consulta y comparación puntual; el mapa de calor, para ver el patrón global.
- En el ejemplo de la guía, la columna "Nota" ya trae una categoría (Sobresaliente, Notable, Suspenso). Eso es un resaltado **por reglas**, no por gradiente: Alberto tiene 4,9 de media y se pinta en rojo con "Suspenso"; Matías tiene 10,0, en verde, con "Matrícula".

| | Mapa de calor | Tabla de resaltado |
|---|---|---|
| Número visible | Opcional | **Sí** |
| Objetivo | Ver el patrón global | Consultar y comparar valores puntuales |
| Color | Gradiente continuo | Reglas o gradiente |
| Mejor con | Muchas celdas | Pocas filas y columnas |

![Tabla de resaltado: entregas dentro del plazo](../img/tabla_resaltado.png)

*(Datos inventados.)* **Lectura:** Centro baja de 85 % en las semanas 3 y 4 y Occidente mejora cada semana. **Decisión:** intervenir Centro y replicar lo que hizo Occidente. El script confirma las cuatro celdas por debajo de 85 %: Centro S3 y S4, Occidente S1 y S2.

⚠️ **Cuidado:** resaltar todo no resalta nada. Define pocas reglas (por ejemplo, tres colores) y explícalas en una leyenda.

## 5. Diagrama de árbol

Es la parte más confusa de la guía, porque junta tres cosas distintas. Para la actividad hay que aclarar **de cuál se habla**.

| Tipo | Qué muestra | Cómo se lee |
|---|---|---|
| **Árbol de probabilidad** | Cada rama es un resultado posible y lleva su probabilidad | Se **multiplican** las probabilidades a lo largo de la rama; las hojas suman 1 |
| **Árbol jerárquico o conceptual** | Raíz → ramas → hojas, de lo general a lo específico (la guía lo compara con el diagrama de Ishikawa) | Se lee de arriba abajo, o de izquierda a derecha |
| **Treemap** | Rectángulos anidados cuya **área** es proporcional a un valor | Se compara el tamaño y el color de cada rectángulo |

Partes de un árbol: **nodo raíz**, **ramas** y **hojas**.

### 5.1 Árbol de probabilidad (ejemplo de la guía, verificado)

Una pieza pasa por dos controles: P(defecto en el control 1) = 0,10 y P(defecto en el control 2 dado defecto en el 1) = 0,50. La probabilidad de que fallen ambos es 0,10 × 0,50 = **0,05**.

### 5.2 Árbol de probabilidad aplicado (datos inventados, verificado en el script)

| Rama | Cálculo | Probabilidad |
|---|---|---|
| A tiempo y con reclamo | 0,85 × 0,05 | **0,0425** |
| A tiempo y sin reclamo | 0,85 × 0,95 | **0,8075** |
| Tarde y con reclamo | 0,15 × 0,40 | **0,0600** |
| Tarde y sin reclamo | 0,15 × 0,60 | **0,0900** |
| **Suma de las hojas** | | **1,0000** |

- P(reclamo) = 0,0425 + 0,0600 = **0,1025** (10,25 %).
- El 15 % de las entregas que llega tarde produce 0,06 de esos 0,1025 reclamos, es decir, el **58,5 % (≈ 59 %)** de los reclamos.
- **Decisión:** reducir los retrasos es la palanca principal para bajar los reclamos.

Conexión con **ADME (T2):** es la regla de la multiplicación y la probabilidad total, y con T2 UD9 (análisis de decisiones) los árboles de decisión.

### 5.3 Treemap *(complemento: Shneiderman, 1992)*

El treemap divide un rectángulo en rectángulos más pequeños, de modo que el **área** de cada uno es proporcional a un valor; el **color** puede codificar una segunda variable.

![Treemap de ventas y margen por categoría](../img/treemap_categorias.png)

*(Datos inventados; el script comprueba que cada área coincide con su participación.)* **Lectura:** Restaurantes suma el 46 % de las ventas; Supermercado pesa el 24 % con el menor margen (6 %). **Decisión:** revisar costos y precios en Supermercado.

⚠️ **Cuidado:**
- El ojo compara **áreas peor que longitudes**: con valores casi iguales no se distingue cuál es mayor; usa barras ordenadas.
- Con muchas categorías pequeñas se vuelve ilegible.
- Ponle leyenda al color y etiquetas al área, y escribe el valor.

## 6. Gráfico de velas

🟢 **En palabras simples:** una "vela" por periodo que muestra dónde abrió el precio, dónde cerró y hasta dónde llegó arriba y abajo.

🔵 **Definición técnica:**
- Cada vela resume un periodo con 4 valores (OHLC, por sus siglas en inglés): **apertura, máximo, mínimo y cierre**.
- **Cuerpo:** el rango entre apertura y cierre. Su color indica si el precio subió o bajó. Una convención común es verde y rojo, pero cambia según el país y la plataforma; en mis ejemplos uso azul y naranja y pongo leyenda.
- **Sombra o mecha:** las líneas finas llegan hasta el máximo y el mínimo del periodo.
- La guía atribuye la invención a Homma, un comerciante de arroz de Sakata. *(Complemento)* Nison (2001) fue quien la difundió en Occidente.

| Parte | Qué indica |
|---|---|
| Cuerpo | Apertura y cierre |
| Color del cuerpo | Si cerró por encima o por debajo de la apertura |
| Mecha superior | Hasta dónde llegó el máximo |
| Mecha inferior | Hasta dónde llegó el mínimo |

**Ejemplo:** una vela con apertura 100, máximo 108, mínimo 97 y cierre 106 tiene el cuerpo entre 100 y 106 (subió), una mecha superior hasta 108 (2 sobre el cierre) y una inferior hasta 97 (3 bajo la apertura).

![Gráfico de velas: precio diario de un insumo](../img/velas_insumo.png)

*(Datos inventados.)* **Lectura:** bajó los días 3 y 4, tocó el mínimo (96) el día 5 y llegó al máximo (109) el día 8. **Decisión:** anticipar compras cuando el precio se acerque a mínimos recientes.

⚠️ **Cuidado:** la vela **describe** lo que pasó. Los "patrones de velas" son heurísticas del análisis técnico, no leyes. No cito evidencia sobre su poder predictivo porque no la verifiqué. El eje de precio no parte de cero y eso es aceptable aquí, porque lo que importa es la posición y el rango, no la longitud de una barra; aun así, hay que decirlo.

---

## 🗺️ Way of Work — Elegir y calibrar un gráfico alternativo (calor, resaltado, árbol o velas)

Checklist para no usar estos gráficos "porque se ven bien".

| Paso | Qué hago | Con qué |
|---|---|---|
| 1. Pregunta | ¿Intensidad en una matriz, números exactos con alerta, descomposición de un total o evolución por periodo? | Tabla de la sección 9 |
| 2. ¿Necesito el número? | Si sí → tabla de resaltado; si solo el patrón → mapa de calor | Sección 4 |
| 3. Escala de color | Un tono, de claro a oscuro, con leyenda y apta para daltonismo; sin arcoíris | Crameri et al. (2020) |
| 4. Aclarar qué árbol | ¿Probabilidad, jerarquía o treemap? En probabilidad, verifico que las hojas sumen 1; en treemap, que las áreas sumen 100 % | `elementos_graficos_iii.py` |
| 5. Comparar áreas con cuidado | Si los valores son casi iguales o hay muchas categorías → barras ordenadas | Viz UD2 (precisión) |
| 6. Velas: describir, no predecir | Definir la convención de color, decir que el eje no parte de cero y no presentar patrones como leyes | Nison (2001) |
| 7. Contexto | Título con la conclusión, leyenda, unidades, fuente y "datos ilustrativos" si aplica | Viz UD2 (contexto y narrativa) |

**Aviso:** si el gráfico no responde a una pregunta concreta, cámbialo por una tabla o por barras.

---

## 7. Equivalencias en BI y código *(complemento)*

| Tarea | Power BI | R (ggplot2) | Python |
|---|---|---|---|
| Mapa de calor | Matriz + formato condicional | `geom_tile()` + `scale_fill_gradient()` | `imshow` / `seaborn.heatmap` |
| Tabla de resaltado | Matriz o Tabla + formato condicional | `kableExtra` / `gt` con `cell_fill` **[verificar]** | `DataFrame.style.background_gradient` |
| Treemap | Visual nativo Treemap | paquete `treemapify` **[verificar]** | `squarify` o un rectángulo calculado a mano (como en el script) |
| Árbol de probabilidad | Medidas DAX | multiplicar en un `data.frame` | multiplicar en una lista de ramas |
| Velas | Visual personalizado | `tidyquant::geom_candlestick` **[verificar]** | `mplfinance` o `Rectangle` de matplotlib (como en el script) |

Los nombres de paquetes marcados **[verificar]** no los probé; confírmalos antes de usarlos en una entrega.

## 8. Precauciones sobre la guía

1. **"Diagrama de árbol" mezcla tres cosas** (probabilidad, jerarquía, treemap) y menciona dendrogramas e Ishikawa de pasada. Para la actividad, aclara de cuál hablas.
2. **Los colores oscuros no siempre significan "bajo".** Es convención, no norma. Define siempre la leyenda.
3. **Mapa de calor y tabla de resaltado se parecen.** La diferencia práctica es si el valor numérico sigue visible y cuál es el objetivo (patrón global frente a consulta puntual). La guía no lo explica con claridad.
4. **Escala arcoíris:** es la trampa más común en mapas de calor (Crameri et al., 2020).
5. **Las velas describen, no predicen.** La guía las presenta como herramienta de trading; la lectura de patrones es heurística.
6. **Treemap con muchas categorías pequeñas** se vuelve ilegible.
7. **Recursos genéricos:** los Recursos de esta semana (dispersión, histogramas, burbujas, barras) no son específicos de esta unidad.
8. **Bibliografía:** el PDF dice "Nussbaumer, C. (2017)". La autora publica como Cole Nussbaumer **Knaflic**, y así hay que citarla en APA. Los artículos en español de la lista salieron ilegibles en la extracción y no los cito **[verificar]**.
9. **Referencias por confirmar:** la editorial exacta de Nison (2001) aparece como New York Institute of Finance, Prentice Hall Press o Penguin Putnam según el catálogo, y el DOI de Wilkinson y Friendly (2009) no lo confirmé.

## 9. Elegir el gráfico según la pregunta

| Pregunta | Gráfico |
|---|---|
| ¿Dónde se concentra la intensidad entre dos categorías (día × hora, zona × edad)? | Mapa de calor |
| ¿Cuáles son los números exactos y, a la vez, cuáles destacan? | Tabla de resaltado |
| ¿Cómo se descompone un todo o un proceso en partes? | Diagrama de árbol (treemap si el área importa) |
| ¿Cómo evolucionó un precio en cada periodo? | Gráfico de velas |

## 10. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *Matriz "zona × rango de edad" con el ingreso medio: ¿mapa de calor o tabla de resaltado?* Para **detectar rápido dónde se concentra el ingreso alto**, un mapa de calor: con una escala de claro a oscuro el ojo encuentra las celdas fuertes sin leer números. Si la gerencia también necesita el **valor exacto**, una tabla de resaltado, que conserva el número y suma el color de fondo; en Power BI es un visual Matriz con formato condicional (Microsoft, s. f.-b). En ambos casos, leyenda de color y sin arcoíris (Crameri et al., 2020).
2. *Treemap para cinco categorías con ventas casi iguales.* El treemap codifica el valor en el **área**, y el ojo compara áreas peor que longitudes; con valores casi iguales los cinco rectángulos se ven parecidos. Además, con solo cinco categorías no aporta nada que un gráfico simple no dé. Propongo **barras ordenadas de mayor a menor con etiquetas de valor**. El treemap sirve con **muchas categorías jerárquicas** y cuando importa la participación relativa (Shneiderman, 1992).
3. *Vela de cuerpo muy corto con mechas muy largas.* Dice que el precio cerró casi donde abrió, pero durante el periodo llegó mucho más arriba y mucho más abajo: mucha oscilación y, al final, nadie ganó (indecisión o volatilidad). **No se sabe** el **orden** de los movimientos (si primero subió y luego cayó, o al revés), ni qué pasó dentro del periodo, ni la **causa**. Una vela describe lo que pasó; no predice.

## 11. Actividad Práctica 1 de la semana

La Actividad Práctica 1 ("La visualización de datos") pide una presentación original con los principales gráficos, un ejemplo práctico de cada uno y una infografía sobre mapa de calor, tabla de resaltado, diagrama de árbol y gráfico de velas. El resumen de lo entregado y los criterios de evaluación están en [`actividades/Actividad-Practica-1-Visualizacion-de-Datos.md`](../actividades/Actividad-Practica-1-Visualizacion-de-Datos.md).

## 12. Conexiones con lo ya estudiado

- **UD2 y UD3 (Viz):** precisión (ejes y áreas), contexto y narrativa; la dispersión y la elección del elemento gráfico.
- **UD4 (Viz):** histograma, bala y mapas; el mapa de calor matricial se parece al mapa de coropletas, pero la matriz no es geográfica.
- **R, UD5 (T4):** en ggplot2 el color de un mapa de calor se controla con `scale_fill_*`; la unidad de ejes de R muestra cómo no engañar con una escala recortada.
- **ADME (T2):** multiplicación de probabilidades y probabilidad total (árbol de probabilidad).

## 🧠 Lo que debes recordar

- Mapa de calor = **color** para ver el patrón; tabla de resaltado = **número + color**.
- Árbol: probabilidad (ramas con probabilidades que se multiplican), jerarquía (de general a específico) o **treemap** (área = valor).
- Vela = **OHLC**: cuerpo (apertura–cierre) + mechas (máximo–mínimo); describe, no predice.
- La escala de color: perceptualmente uniforme, con leyenda y apta para daltonismo.
- Cada gráfico responde a una pregunta distinta. Primero la pregunta, después el gráfico.

## Referencias (APA 7)

Crameri, F., Shephard, G. E., y Heron, P. J. (2020). The misuse of colour in science communication. *Nature Communications, 11*, Artículo 5444. https://doi.org/10.1038/s41467-020-19160-7

Knaflic, C. N. (2017). *Storytelling con datos: Visualización de datos para profesionales* (L. Garín Fominaya, Trad.). Anaya Multimedia. (Obra original publicada en 2015)

Microsoft. (s. f.-a). *Treemaps in Power BI*. Microsoft Learn. https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-treemaps

Microsoft. (s. f.-b). *Conditional formatting in Power BI visuals*. Microsoft Learn. https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-conditional-formatting

Nison, S. (2001). *Japanese candlestick charting techniques: A contemporary guide to the ancient investment techniques of the Far East* (2.ª ed.). New York Institute of Finance.

Shneiderman, B. (1992). Tree visualization with tree-maps: 2-d space-filling approach. *ACM Transactions on Graphics, 11*(1), 92–99. https://doi.org/10.1145/102377.115768

Universidad DaVinci. (s. f.). *Elementos gráficos III* [Material de la Unidad 5]. Presentación y Visualización de Datos. LMS Universidad DaVinci.

Wilkinson, L., y Friendly, M. (2009). The history of the cluster heat map. *The American Statistician, 63*(2), 179–184. https://www.datavis.ca/papers/vita/WilkinsonFriendly2009.html

> Pendiente de confirmar: la editorial de Nison (2001) en tu ejemplar, los dos enlaces de Microsoft Learn (verificados por búsqueda, no abiertos completos) y el DOI de Wilkinson y Friendly (2009).
