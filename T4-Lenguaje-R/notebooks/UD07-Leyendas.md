# UD07 · Leyendas en ggplot2 — Descubrimiento de Conocimiento con Lenguaje R (T4)

> **Fuente:** guía académica "Unidad 7 – Leyendas" (LMS UDaVinci, 31 pp.). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son del curso, no de la unidad) y no aportan material específico de leyendas. El PDF trae mezclados varios bloques de código, pero se reconstruyen; lo que no se pudo confirmar está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión y respuestas modelo (sección 11). Semana 7: **sin foro y sin actividad práctica** (la asignatura no tiene foros).
> **Sobre el código:** R **no está disponible en mi entorno de trabajo**, así que el código R **no se ejecutó**: córrelo en RStudio. Usa solo `airquality` (incluido en R). Ver [`codigo/leyendas_ggplot.R`](../codigo/leyendas_ggplot.R). Lo que sí se ejecutó es una **ilustración en Python** (matplotlib, datos inventados) de la posición de la leyenda, el tamaño de los símbolos, la leyenda manual y el problema de las etiquetas por posición: [`codigo/leyendas_ilustracion.py`](../codigo/leyendas_ilustracion.py). Es una analogía; matplotlib no es ggplot2.
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.
> **Aviso de autoría:** como en las unidades de Ejes y Títulos, el material es una adaptación del tutorial público de Scherer (2019): el código (dataset `chic`, `darkgoldenrod1`, `Playfair`) coincide con ese tutorial. Si usas esas ideas en una entrega, cita a Scherer. El dataset `chic` no lo tenemos; uso `airquality`.

---

## 1. Resumen ejecutivo

- Una leyenda explica **qué significa cada color, forma o tamaño**. ggplot2 la crea sola cuando una variable se asigna a una estética dentro de `aes()`.
- Hay tres sitios para tocarla: la **escala** (qué dice: título y etiquetas), la **guía** (cómo se dibuja: `guides()`, `guide_legend()`) y el **tema** (cómo se ve: `theme()`).
- Las 14 tareas de la guía: apagarla, quitar su título, moverla (incluso dentro del panel), cambiar su dirección, darle estilo al título, cambiar el título, reordenar las claves, cambiar las etiquetas, cambiar el fondo de las claves, agrandar los símbolos, dejar una capa fuera, armarla a mano y usar otros estilos para variables continuas.
- Desde ggplot2 3.5.0 las coordenadas dentro del panel van en `legend.position.inside`, con `legend.position = "inside"`.
- **Imprecisiones de la guía:** valores de posición traducidos al español, un paréntesis de más, etiquetas por posición después de reordenar los niveles, `guide_bins()` y `guide_coloursteps()` aplicadas a una escala continua, y un "rojo" que en el código es naranja (sección 10).

## 2. Ruta de estudio

1. Leyenda por defecto y las tres capas (escala, guía, tema)
2. Quitar la leyenda o su título
3. Posición y dirección
4. Título y etiquetas
5. Claves: orden, fondo y tamaño
6. Capas fuera de la leyenda y leyendas manuales
7. Variables continuas: otros estilos
8. Way of Work, imprecisiones y autoevaluación

## 📌 Aplicación profesional

- **Plataforma de domicilios:** una línea por zona con la leyenda a la derecha obliga a mirar de un lado a otro; con etiquetas directas o una leyenda arriba, horizontal, se lee de corrido. Si el gráfico es de una sola serie, la leyenda sobra: `theme(legend.position = "none")`.
- **Clínica veterinaria:** en un gráfico de puntos muy pequeños por especie, los símbolos de la leyenda se pierden; `override.aes = list(size = 6)` los vuelve legibles sin tocar el gráfico.
- **Power BI:** equivale a *Formato > Leyenda* (posición, título, fuente, ocultar). La leyenda manual no tiene equivalente directo: se arma con una tabla de apoyo o un cuadro de texto.

---

## 3. Tres sitios donde se toca una leyenda

| Si quieres cambiar… | Se hace en… | Ejemplo |
|---|---|---|
| **Qué dice** (título, etiquetas, orden) | La **escala** | `scale_color_discrete(name = , labels = )`, `labs(color = )` |
| **Cómo se dibuja** (dirección, símbolos, número de columnas) | La **guía** | `guides(color = guide_legend(direction = , override.aes = ))` |
| **Cómo se ve** (posición, fondo, fuente) | El **tema** | `theme(legend.position = , legend.key = , legend.title = )` |

- Una leyenda existe **solo** si la estética está mapeada a una variable dentro de `aes()`. Si fijas `color = "red"` fuera de `aes()`, no hay leyenda.
- El título por defecto es el nombre de la estética (`color`, `shape`, `size`).
- Si dos estéticas se mapean a la misma variable (`color = Mes, shape = Mes`) y tienen el mismo título y etiquetas, ggplot2 las **fusiona** en una sola leyenda.

## 4. Las tareas, una por una

| # | Tarea | Código | Se toca en |
|---|---|---|---|
| 1 | Ver la leyenda por defecto | `aes(color = Mes)` | — |
| 2 | Apagarla (todas) | `theme(legend.position = "none")` | Tema |
| 2 | Apagar solo una | `guides(color = "none")` o `scale_color_discrete(guide = "none")` | Guía/escala |
| 3 | Quitar su título | `theme(legend.title = element_blank())`, `labs(color = NULL)` o `name = NULL` | Tema/escala |
| 4 | Moverla | `theme(legend.position = "top")` (valores: `"top"`, `"right"`, `"bottom"`, `"left"`) | Tema |
| 4 | Ponerla dentro del panel | `legend.position = "inside"` + `legend.position.inside = c(x, y)` | Tema |
| 5 | Cambiar su dirección | `guides(color = guide_legend(direction = "horizontal"))` | Guía |
| 6 | Estilo del título | `theme(legend.title = element_text(color, size, face, family))` | Tema |
| 7 | Cambiar el texto del título | `labs(color = "…")` (lo más simple), `scale_color_discrete(name = )` o `guide_legend("…")` | Escala |
| 8 | Orden de las claves | Cambiar los niveles del factor (`factor(..., levels = )`, `fct_rev()`) | Datos |
| 9 | Cambiar las etiquetas | `scale_color_discrete(labels = c(...))` | Escala |
| 10 | Fondo de las claves | `theme(legend.key = element_rect(fill = ))`; `fill = NA` lo quita | Tema |
| 11 | Tamaño de los símbolos | `guides(color = guide_legend(override.aes = list(size = 6)))` | Guía |
| 12 | Dejar una capa fuera | `geom_rug(show.legend = FALSE)` | Capa |
| 13 | Leyenda manual | `aes(color = "texto")` + `scale_color_manual()` + `override.aes` | Escala/guía |
| 14 | Otros estilos | `guide_colourbar()`, `guide_legend()`, `guide_bins()`, `guide_coloursteps()` | Guía |

- **Posición:** la documentación de `guide_legend()` indica que su posición puede ser `"top"`, `"right"`, `"bottom"`, `"left"` o `"inside"` *(complemento)*. La guía los traduce al español ("superior", "derecha"…); **en el código se escriben en inglés**.
- **Cambio de versión:** desde ggplot2 3.5.0, dar un vector numérico a `theme(legend.position)` está desaprobado; se usa `legend.position = "inside"` con `legend.position.inside = c(...)` *(complemento; la guía lo dice también)*.
- **`override.aes`:** es una lista que cambia las propiedades estéticas **solo de las claves de la leyenda**, no del gráfico. La documentación de `guide_legend()` lo describe así: una lista que especifica parámetros estéticos de las claves de la leyenda *(complemento)*. Un uso clásico es devolver `alpha = 1` a los símbolos cuando los puntos del gráfico son muy transparentes.

## 5. Posición, símbolos y leyenda manual (ilustración en Python)

![Posición, símbolos y leyenda manual](../img/leyendas_ilustracion.png)

*(Datos inventados: 146 observaciones de temperatura en dos años, por estación. Generada por `codigo/leyendas_ilustracion.py`; matplotlib no es ggplot2.)*

Lo que mide el script:

- **A:** leyenda fuera del panel, arriba y horizontal. No tapa nada.
- **B:** leyenda dentro del panel. Según la esquina, quedan bajo la caja de la leyenda **21** puntos (abajo-izquierda), **11** (abajo-derecha), **11** (arriba-izquierda) y **17** (arriba-derecha). El número depende del tamaño de la figura; lo que importa es que **dentro del panel hay que mirar dónde hay datos** y dejar el fondo transparente (`legend.background = element_rect(fill = "transparent")`), como hace la guía.
- **C:** el área del símbolo de la leyenda pasa de 14 a 84 pt² (×6). Es la analogía de `override.aes = list(size = 6)`.
- **D:** una leyenda de **una línea gris y un punto naranja**. Cada símbolo se dibuja con solo lo que necesita (la línea sin punto, el punto sin línea): en ggplot2 eso es `override.aes = list(linetype = c(1, 0), shape = c(NA, 16))`.

## 6. Leyenda manual y el orden de los niveles

- ggplot2 **no crea leyenda** si no mapeas una estética a una variable. Para forzarla, se mapea a una **cadena de texto dentro de `aes()`** (`aes(color = "línea")`), y los colores reales se dan con `scale_color_manual(values = c("línea" = "gray", "puntos" = "darkorange2"))`.
- `override.aes` recibe vectores **en el orden de los niveles de la leyenda** (alfabético por defecto). Si cambias los nombres, revisa que cada símbolo siga con su etiqueta.
- **Etiquetas por posición vs por nombre.** `labels = c("a", "b", "c", "d")` se asigna **por posición**: el primero va al primer nivel. Si antes reordenaste los niveles (tarea 8), las etiquetas quedan corridas. En la ilustración, tras reordenar a *Winter, Spring, Summer, Autumn*, las etiquetas de la guía (`"Mar—May"`, `"Jun—Aug"`, `"Sep—Nov"`, `"Dec—Feb"`) dejan **las cuatro estaciones mal rotuladas** (Winter quedaría como "Mar—May"). La solución es un **vector con nombres**: `labels = c("Winter" = "Dec—Feb", "Spring" = "Mar—May", ...)`.

## 7. Variables continuas: otros estilos

| Guía | Para qué | Nota |
|---|---|---|
| `guide_colourbar()` | Barra de color continua; es la **predeterminada** para una variable continua | — |
| `guide_legend()` | Fuerza claves discretas en ciertos cortes | Funciona con una variable continua |
| `guide_bins()` | Versión **binned** de `guide_legend()` | La documentación indica que es para escalas binned (`scale_*_binned()`) *(complemento)* |
| `guide_coloursteps()` | Versión **discretizada** de la barra de color | Intencionada para escalas de color o relleno binned (`scale_color_binned()`) *(complemento)* |

La guía aplica `guide_bins()` y `guide_coloursteps()` directamente sobre `color = temp` (continua). La documentación de ggplot2 las describe para **escalas binned**; lo seguro es añadir `scale_color_binned()` antes, como en [`leyendas_ggplot.R`](../codigo/leyendas_ggplot.R) **[verificar si en tu versión corre sin aviso sobre la escala continua]**.

## 8. Ejemplos en R (no ejecutados; usan `airquality`)

```r
library(tidyverse)

aq <- airquality |>
  mutate(Mes = factor(Month, levels = 5:9,
                      labels = c("Mayo", "Junio", "Julio", "Agosto", "Septiembre")),
         Fecha = as.Date(paste(1973, Month, Day, sep = "-")))

base <- ggplot(aq, aes(Fecha, Temp, color = Mes)) +
  geom_point() +
  labs(x = "Fecha", y = "Temperatura (°F)")

# 1. Quitar la leyenda, o solo su título
base + theme(legend.position = "none")
base + labs(color = NULL)

# 2. Dentro del panel (ggplot2 >= 3.5.0), con fondo transparente
base + theme(legend.position = "inside",
             legend.position.inside = c(.15, .85),
             legend.background = element_rect(fill = "transparent"))

# 3. Arriba y horizontal
base + theme(legend.position = "top") +
  guides(color = guide_legend(direction = "horizontal"))

# 4. Etiquetas por NOMBRE (no dependen del orden) y símbolos más grandes
base +
  scale_color_discrete(name = "Mes:",
                       labels = c("Mayo" = "may", "Junio" = "jun", "Julio" = "jul",
                                  "Agosto" = "ago", "Septiembre" = "sep")) +
  guides(color = guide_legend(override.aes = list(size = 6)))

# 5. Leyenda manual: una línea y un punto
julio <- filter(aq, Month == 7)
ggplot(julio, aes(Day, Ozone)) +
  geom_line(aes(color = "línea")) +
  geom_point(aes(color = "puntos")) +
  scale_color_manual(name = NULL, guide = "legend",
                     values = c("puntos" = "darkorange2", "línea" = "gray")) +
  guides(color = guide_legend(override.aes = list(linetype = c(1, 0),
                                                  shape = c(NA, 16))))
```

El archivo completo, con las 14 tareas, está en [`codigo/leyendas_ggplot.R`](../codigo/leyendas_ggplot.R).

---

## 🗺️ Way of Work — Dar a un gráfico una leyenda clara y bien ubicada (ggplot2)

Checklist para que la leyenda ayude a leer y no estorbe.

| Paso | Qué hago | Función en R |
|---|---|---|
| 1. ¿La necesito? | Si hay una sola serie o la información ya está en el título o en etiquetas directas, la quito | `theme(legend.position = "none")` |
| 2. Título | Si el nombre de la variable es claro, lo quito; si no, lo reescribo con unidades | `labs(color = NULL)` o `labs(color = "…")` |
| 3. Posición | Arriba o abajo (horizontal) para pocas claves; a la derecha para muchas. Dentro del panel solo si hay un espacio vacío | `legend.position`, `legend.position.inside` |
| 4. Orden y etiquetas | Ordeno los niveles en el factor; pongo las etiquetas **por nombre** | `fct_relevel()`, `labels = c(nombre = "…")` |
| 5. Símbolos | Si los puntos son pequeños o transparentes, agrando las claves | `override.aes = list(size = , alpha = 1)` |
| 6. Capas | Dejo fuera de la leyenda las capas auxiliares (alfombra, líneas de referencia) | `show.legend = FALSE` |
| 7. Revisar | ¿La leyenda tapa datos? ¿Se entiende sin leer el texto de al lado? ¿Cada símbolo corresponde a su etiqueta? | Vista previa y exportar |

**Aviso:** una leyenda dentro del panel sin fondo transparente puede ocultar puntos; con fondo, también (21 puntos en una esquina de la ilustración). Mejor fuera, o en el hueco que quede libre.

---

## 9. Equivalencias R · Python · Power BI *(complemento)*

| Tarea | R (ggplot2) | Python (matplotlib) | Power BI |
|---|---|---|---|
| Quitar la leyenda | `legend.position = "none"` | `ax.get_legend().remove()` | Leyenda: desactivar |
| Moverla | `legend.position = "top"` | `ax.legend(loc=, bbox_to_anchor=)` | Leyenda > Posición |
| Dentro del panel | `"inside"` + `legend.position.inside` | `ax.legend(loc="lower left")` | (posición fija; se superpone con un cuadro de texto) |
| Horizontal | `guide_legend(direction = "horizontal")` | `ncol = n` | (según la posición) |
| Título | `labs(color = )` | `title=` en `ax.legend()` | Leyenda > Título |
| Orden de las claves | Niveles del factor | `handles` y `labels` en orden | Orden del campo en la leyenda |
| Tamaño de los símbolos | `override.aes = list(size = )` | `markerscale=` | (no editable) |
| Leyenda manual | `scale_color_manual()` + `override.aes` | `Line2D` en `handles` | (no equivalente directo) |

## 10. Imprecisiones de la guía

- **Valores de posición traducidos:** la guía escribe `"superior"`, `"derecha"`, `"inferior"` e `"izquierda"`. En el código van en inglés: `"top"`, `"right"`, `"bottom"`, `"left"` (y `"none"`, `"inside"`).
- **Paréntesis de más:** en el ejemplo del título de la leyenda (sección 7 de la guía), `aes(x = date, y = temp, color = season)))` trae un `)` sobrante y no corre.
- **Etiquetas por posición tras reordenar:** la guía reordena los niveles (sección 8) y luego asigna etiquetas por posición (sección 9); quedan corridas (ver sección 6).
- **`face = 2`:** es válido (2 equivale a negrita), pero el resto de la guía usa `"bold"`; confunde. Mejor un solo estilo.
- **`guide_bins()` y `guide_coloursteps()` sobre una variable continua:** la documentación las describe para escalas binned (sección 7) **[verificar]**.
- **Rojo que en el código es naranja:** la guía dice "puntos rojos" y el código usa `darkorange2`.
- **Comillas rectas y curvas mezcladas:** `labs(x = "Year", y = "Ozone”)` tiene una comilla de cierre curva y da error si se copia tal cual.
- **Versión no indicada:** la guía menciona 3.5.0 para `legend.position.inside`, pero no dice con qué versión corren los demás ejemplos. Al preparar esta unidad, CRAN mostraba la 4.0.1 **[verificar en tu equipo con `packageVersion("ggplot2")`]**.
- **Fuente "Playfair":** se usa sin cargarla con `showtext` (ver UD6); sin eso, usa la fuente por defecto.
- **Ejemplos con `chic`:** el dataset de la guía no lo tenemos; no se pueden reproducir tal cual.
- **Texto mezclado en el PDF:** varios bloques de código salieron revueltos y el cierre "Recuerda" trae un elemento multimedia que no se ve **[verificar]**.

## 11. Preguntas de repaso con respuesta

1. *El gráfico de una sola serie (pedidos por mes) tiene leyenda y título "Zona". ¿Qué haces y con qué dos líneas?* Si hay una sola serie, la leyenda sobra: `theme(legend.position = "none")`. Si se mantiene, se quita solo el título con `labs(color = NULL)`. Se decide por la lectura: ¿el lector necesita saber qué significa ese color?
2. *Tienes `color = Mes` y `shape = Mes`; quieres conservar solo la de las formas. ¿Cómo?* `guides(color = "none")` (o `scale_color_discrete(guide = "none")`). `legend.position = "none"` no sirve porque quita **todas** las leyendas.
3. *Pones la leyenda dentro del panel con `legend.position = c(.15, .85)` y recibes un aviso. ¿Qué cambió y cómo se escribe hoy?* Desde ggplot2 3.5.0 el vector numérico en `legend.position` está desaprobado: `theme(legend.position = "inside", legend.position.inside = c(.15, .85))`. Conviene fondo transparente y revisar que no tape puntos.
4. *Reordenaste los niveles y las etiquetas salen corridas. ¿Por qué y cómo lo evitas?* Un vector de etiquetas sin nombres se asigna **por posición** al orden actual de los niveles. Se evita con un vector con nombres (`labels = c("Winter" = "Dec—Feb", ...)`).
5. *¿Para qué sirve `override.aes` y en qué se diferencia de cambiar el `size` en `geom_point()`?* Cambia solo las **claves de la leyenda**; el `size` de `geom_point()` cambia los puntos del gráfico. Sirve para agrandar símbolos o devolver `alpha = 1` cuando los puntos son muy transparentes.

## 12. Conexiones con lo ya estudiado

- **R, UD4 (ggplot2 como librería):** la leyenda nace del mapeo de una estética en `aes()`; las escalas la configuran.
- **R, UD5 (Ejes) y UD6 (Títulos):** mismas herramientas (`labs`, `theme`, `element_text`); la leyenda comparte `scale_*` con los ejes y el estilo de texto con los títulos.
- **R, UD6 (Títulos):** `showtext` para la fuente del título de la leyenda.
- **Viz UD2 (contexto y narrativa) y UD5:** una leyenda con colores es una decisión de diseño; ver también el uso de la escala de color en el mapa de calor.
- **Viz UD6:** en un treemap o una red, la leyenda del color debe ser tan clara como el título.

## 🧠 Lo que debes recordar

- La leyenda aparece al mapear una estética a una variable dentro de `aes()`.
- Tres sitios: **escala** (qué dice), **guía** (cómo se dibuja), **tema** (cómo se ve).
- `legend.position = "none"` quita todas; `guides(color = "none")` quita una.
- `legend.position = "inside"` con `legend.position.inside` desde ggplot2 3.5.0.
- Etiquetas **por nombre**, no por posición, si reordenas los niveles.
- `override.aes` cambia solo las claves de la leyenda; `show.legend = FALSE` deja una capa fuera.
- Leyenda manual: cadena dentro de `aes()` + `scale_color_manual()` + `override.aes`.
- Variable continua: `guide_colourbar()` por defecto; `guide_bins()` y `guide_coloursteps()` con escalas binned.

## Referencias (APA 7)

ggplot2. (s. f.). *Legend guide (guide_legend)*. https://ggplot2.tidyverse.org/reference/guide_legend.html

ggplot2. (s. f.). *A binned version of guide_legend (guide_bins)*. https://ggplot2.tidyverse.org/reference/guide_bins.html

ggplot2. (s. f.). *Discretized colourbar guide (guide_coloursteps)*. https://ggplot2.tidyverse.org/reference/guide_coloursteps.html

Scherer, C. (2019, 5 de agosto). *A ggplot2 tutorial for beautiful plotting in R*. https://www.cedricscherer.com/2019/08/05/a-ggplot2-tutorial-for-beautiful-plotting-in-r/

Tidyverse. (2024). *ggplot2 3.5.0* [Notas de la versión]. GitHub. https://github.com/tidyverse/ggplot2/releases/tag/v3.5.0

Universidad DaVinci. (s. f.). *Leyendas* [Material de la Unidad 7]. Descubrimiento de Conocimiento con Lenguaje R. LMS Universidad DaVinci.

van den Brand, T. (2024, febrero). *ggplot2 3.5.0: Legends*. Tidyverse Blog. https://tidyverse.org/blog/2024/02/ggplot2-3-5-0-legends/

Wickham, H. (2016). *ggplot2: Elegant graphics for data analysis* (2.ª ed.). Springer. https://doi.org/10.1007/978-3-319-24277-4

> Pendiente de confirmar: la fecha exacta de la entrada del blog de tidyverse y de las notas de la versión 3.5.0 (se tomó el mes de la URL), las URL de la documentación de ggplot2 (verificadas por búsqueda, no abiertas completas) y los puntos marcados **[verificar]** de la sección 10.
