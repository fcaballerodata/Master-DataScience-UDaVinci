# UD06 · Títulos en ggplot2 — Descubrimiento de Conocimiento con Lenguaje R (T4)

> **Fuente:** guía académica "Unidad 6 – Títulos" (LMS UDaVinci, 14 pp.). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son del curso, no de la unidad) y no aportan material específico de títulos. El PDF trae mezclados los bloques de código de fuentes y de `theme()`, pero se reconstruyen; lo que no se pudo confirmar está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión (sección 11). Semana 6: **sin foro y sin actividad práctica** (la asignatura no tiene foros).
> **Sobre el código:** R **no está disponible en mi entorno de trabajo**, así que el código R **no se ejecutó**: córrelo en RStudio. Usa solo `airquality` (incluido en R). Ver [`codigo/titulos_ggplot.R`](../codigo/titulos_ggplot.R). Lo que sí se ejecutó es una **ilustración en Python** (matplotlib, datos inventados) de la alineación al panel frente al gráfico completo y del interlineado: [`codigo/titulos_panel_vs_plot.py`](../codigo/titulos_panel_vs_plot.py). Es una analogía; matplotlib no es ggplot2.
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.
> **Aviso de autoría:** como en la unidad de Ejes, el material es una adaptación del tutorial público de Scherer (2019): el código (dataset `chic`, `firebrick`, fuentes `Bangers` y `Playfair Display`) coincide con ese tutorial. Si usas esas ideas en una entrega, cita a Scherer. El dataset `chic` no lo tenemos; uso `airquality`.

---

## 1. Resumen ejecutivo

- El título es lo primero que se lee del gráfico. Esta unidad enseña a **escribirlo** (`labs()`), **darle formato** (`theme()` + `element_text()`), **moverlo** (`hjust`, `plot.title.position`), **cambiarle la fuente** (`showtext`) y **controlar el interlineado** (`\n` + `lineheight`).
- `labs()` agrega cuatro textos: `title`, `subtitle`, `caption` (pie, para la fuente de los datos) y `tag` (etiqueta tipo "Fig. 1"). `NULL` quita uno.
- El formato vive en `theme()`: `plot.title`, `plot.subtitle`, `plot.caption`, `axis.title`, `axis.text`, `legend.title`, `legend.text`.
- `plot.title.position = "plot"` alinea título y subtítulo con **todo el gráfico**, no solo con el panel; arregla el título "pegado" cuando las etiquetas del eje son largas.
- **Imprecisiones de la guía:** `label` en vez de `labels`; `plot.caption` repetido; falta `showtext_auto()`; la fecha de `plot.title.position` sin confirmar (sección 10).

## 2. Ruta de estudio

1. Título, subtítulo, pie y etiqueta (`labs`)
2. Formato y espacio (`theme`, `element_text`, `margin`)
3. Posición (`hjust`, `vjust`, `plot.title.position`)
4. Fuentes no tradicionales (`showtext`)
5. Título de varias líneas (`\n`, `lineheight`)
6. Way of Work, imprecisiones y autoevaluación

## 📌 Aplicación profesional

- **Plataforma de domicilios:** título = conclusión ("Los pedidos suben 12 % los viernes"), subtítulo = qué se mide y el periodo, pie = fuente y fecha de corte. Con `plot.title.position = "plot"` el título queda alineado con el borde del informe aunque el eje Y traiga nombres largos de zonas.
- **Clínica veterinaria:** una misma fuente y un mismo tamaño de título en todos los gráficos del informe, con `theme_set()` al inicio del `.qmd` (UD4).
- **Power BI:** equivale a *Formato > Título* (texto, fuente, tamaño, alineación, color); el subtítulo suele ser un cuadro de texto aparte. La regla es la de **Viz UD2**: el título dice lo que debe entender quien lo lee.

---

## 3. Título, subtítulo, pie y etiqueta

| Elemento | Argumento de `labs()` | Dónde aparece por defecto |
|---|---|---|
| Título | `title` | Arriba a la izquierda |
| Subtítulo | `subtitle` | Debajo del título, en letra más pequeña |
| Pie | `caption` | Abajo a la derecha; para fuentes, notas o derechos de autor |
| Etiqueta | `tag` | Arriba a la izquierda; sirve para rotular subgráficos |

- La documentación de ggplot2 también lista los argumentos `alt` y `alt_insight` (texto alternativo para accesibilidad).
- Un argumento en `NULL` elimina ese texto: `p + labs(subtitle = NULL)`.
- `ggtitle()`, `xlab()` y `ylab()` están marcados como **superados** (siguen funcionando); la recomendación actual es `labs()`.
- Subtítulo y pie existen desde ggplot2 2.2.0, versión que además dejó el título **alineado a la izquierda** por defecto *(complemento)*.
- La documentación sugiere usar título y subtítulo para **explicar el hallazgo principal**.

## 4. Formato y espacio: `theme()` + `element_text()`

`element_text()` acepta, entre otros: `family`, `face` (`"plain"`, `"italic"`, `"bold"`, `"bold.italic"`), `colour`, `size`, `hjust`, `vjust`, `angle`, `lineheight` y `margin`.

- `margin(t, r, b, l)` = arriba, derecha, abajo, izquierda (la regla "trouble"). El ejemplo de la guía, `margin(10, 0, 10, 0)`, deja 10 pt arriba y 10 pt abajo.
- Lo que cambias en `plot.title` lo cambias igual en `plot.subtitle`, `plot.caption`, `axis.title`, `axis.text`, `legend.title` y `legend.text`.
- `element_blank()` borra un elemento (y su espacio).

## 5. Posición del título

| Ajuste | Qué controla | Valores |
|---|---|---|
| `hjust` | Alineación horizontal del texto | 0 = izquierda, 0,5 = centro, 1 = derecha |
| `vjust` | Alineación vertical | 0 = abajo, 1 = arriba |
| `plot.title.position` | Con qué se alinean título y subtítulo | `"panel"` (defecto) o `"plot"` |
| `plot.caption.position` | Con qué se alinea el pie | `"panel"` o `"plot"` |

Con `"plot"`, título y pie se alinean con el gráfico entero (menos márgenes y etiqueta `tag`), no solo con el área del panel.

![Título alineado al panel frente al gráfico completo](../img/titulos_panel_vs_plot.png)

*(Ilustración en matplotlib con datos inventados; generada por `codigo/titulos_panel_vs_plot.py`.)* En la figura de la izquierda el título nace en el borde del eje; en la de la derecha, en el borde de las etiquetas largas. El script mide la diferencia: **256 px** entre un punto de partida y el otro en esta figura de 1200 px de ancho. En R, ese cambio es una sola línea: `theme(plot.title.position = "plot")`.

## 6. Fuentes no tradicionales: `showtext`

- `showtext` permite usar fuentes TrueType, OpenType y fuentes web en los gráficos de R.
- `font_add_google("Nombre en Google Fonts", "alias")` carga la fuente (la descarga la hace `sysfonts`; requiere internet). `font_add(family = "alias", regular = "ruta/archivo.ttf")` sirve para fuentes instaladas en el equipo.
- **`showtext_auto()`** hace que los dispositivos gráficos siguientes dibujen el texto con `showtext`. La guía lo omite en el texto legible **[verificar en el PDF]**, y sin él la fuente suele no aplicarse.
- Se aplica con `element_text(family = "alias")`. Para cambiar **todos** los textos: `theme_set(theme_bw(base_size = 12, base_family = "alias"))`.
- La guía menciona `extrafont` y `ragg` como alternativas y comenta limitaciones técnicas de `showtext`; esas comparaciones dependen de la versión y no las verifiqué **[verificar]**.
- Versión vigente de `showtext` en CRAN al preparar esta unidad: 0.9-8 (21 de marzo de 2026) *(complemento)*.

## 7. Título de varias líneas

El salto de línea se escribe con `\n` dentro del texto, y `lineheight` en `element_text()` ajusta la separación entre líneas. La guía usa `lineheight = .8` (menor que 1: líneas más juntas).

En la ilustración de Python (tamaño 16, dos líneas) la altura del título cambia con el interlineado: **43 px** con `linespacing = 0,8`, **65 px** con 1,2 y **97 px** con 1,8. Es un efecto equivalente, pero no idéntico, al de `lineheight` en ggplot2.

## 8. Ejemplos en R (no ejecutados; usan `airquality`)

```r
library(tidyverse)

base <- ggplot(airquality, aes(x = Temp, y = Ozone)) +
  geom_point(color = "firebrick") +
  labs(x = "Temperatura (°F)", y = "Ozono (ppb)")

# 1. Los cuatro textos en un solo labs()
con_titulos <- base +
  labs(title    = "El ozono sube con la temperatura",
       subtitle = "Observaciones diarias, mayo a septiembre de 1973",
       caption  = "Datos: airquality (incluido en R)",
       tag      = "Fig. 1")

# 2. Formato y espacio del título
con_titulos + theme(plot.title = element_text(face = "bold", size = 14,
                                              margin = margin(10, 0, 10, 0)))

# 3. Posición: centrado, o alineado a todo el gráfico
con_titulos + theme(plot.title = element_text(hjust = .5))
con_titulos + theme(plot.title.position = "plot",
                    plot.caption.position = "plot",
                    plot.caption = element_text(hjust = 0))

# 4. Fuente de Google (necesita internet)
library(showtext)
font_add_google("Playfair Display", "playfair")
showtext_auto()
con_titulos + theme(plot.title = element_text(family = "playfair", size = 18))

# 5. Título de dos líneas con las líneas más juntas
base + ggtitle("Ozono y temperatura\nen Nueva York, 1973") +
  theme(plot.title = element_text(lineheight = .8, size = 16))

# 6. Misma fuente para todos los textos (una vez por sesión)
theme_set(theme_bw(base_size = 12, base_family = "playfair"))
```

Qué pasa en cada uno: el 1 agrega los cuatro textos; el 2 pone el título en negrita con aire arriba y abajo; el 3 muestra las dos formas de alinear; el 4 usa una fuente web; el 5 junta las dos líneas; el 6 cambia la fuente de todo el tema. El archivo completo está en [`codigo/titulos_ggplot.R`](../codigo/titulos_ggplot.R).

---

## 🗺️ Way of Work — Poner títulos claros, bien ubicados y consistentes (ggplot2)

Checklist para que el título ayude a leer el gráfico y no solo lo decore.

| Paso | Qué hago | Función en R |
|---|---|---|
| 1. ¿Qué debe entender quien lo mira? | Escribo el título como la conclusión, no como el nombre de la variable | `labs(title = )` |
| 2. Subtítulo y pie | Subtítulo: qué se mide y el periodo; pie: fuente y fecha de corte | `labs(subtitle = , caption = )` |
| 3. Etiqueta de figura | Si hay varios gráficos, los numero | `labs(tag = )` |
| 4. Jerarquía visual | Título en negrita y más grande que el subtítulo; aire arriba y abajo | `element_text(face, size, margin = margin())` |
| 5. Posición | Si las etiquetas del eje son largas, alineo con todo el gráfico | `plot.title.position = "plot"` |
| 6. Fuente y consistencia | Una fuente para todo el informe, definida una vez | `showtext_auto()` + `theme_set(base_family = )` |
| 7. Revisar | ¿Se entiende sin leer el texto de al lado? ¿La fuente se vio bien en otro equipo? | Vista previa y exportar |

**Aviso:** un título decorativo o una fuente exótica restan credibilidad en un informe de negocio; la guía usa `Bangers` solo como ejemplo de estilo.

---

## 9. Equivalencias R · Python · Power BI *(complemento)*

| Tarea | R (ggplot2) | Python (matplotlib) | Power BI |
|---|---|---|---|
| Título | `labs(title = )` | `ax.set_title(...)` | Formato > Título |
| Subtítulo | `labs(subtitle = )` | segundo texto con `fig.text` | Cuadro de texto |
| Pie con la fuente | `labs(caption = )` | `fig.text(...)` | Cuadro de texto |
| Alinear a la izquierda | `element_text(hjust = 0)` | `ax.set_title(loc="left")` | Alineación del título |
| Alinear con todo el gráfico | `plot.title.position = "plot"` | `fig.text(x, y, ...)` | (no equivalente directo) |
| Interlineado | `lineheight` | `linespacing` | (no editable) |

## 10. Imprecisiones de la guía

- **`label` en vez de `labels`:** en `scale_y_continuous`, el argumento correcto es `labels`; `label` funciona solo por coincidencia parcial (ya aparecía en la unidad de Ejes).
- **`plot.caption` aparece dos veces** en la lista de elementos: descuido de redacción.
- **`hjust = 1` no centra:** 1 es derecha; centrar es 0,5. En el ejemplo de la guía, `hjust = 1` lleva el título al borde derecho.
- **Título "pegado" al panel con etiquetas largas:** no se arregla con `hjust` negativo; se arregla con `plot.title.position = "plot"`.
- **Falta `showtext_auto()`** en el texto legible de la guía; sin esa línea la fuente suele no aplicarse. Si cambias de dispositivo gráfico, reinicia la sesión.
- **"Desde 2019" para `plot.title.position`:** no lo pude confirmar en la documentación, así que no lo cito **[verificar]**.
- **`ggtitle()` y compañía** están superados; la guía los usa, pero `labs()` hace lo mismo.
- **Reproducibilidad de la fuente:** una fuente instalada solo en tu equipo no se verá igual en otro; para entregas compartidas usa una fuente estándar o incrusta el gráfico como imagen.
- **Texto ilegible en el PDF:** los bloques de `showtext` y `theme()` salieron mezclados, y el apartado "Recuerda" trae un elemento multimedia que no se ve **[verificar]**.
- **Ejemplos con `chic`:** el dataset de la guía no lo tenemos; no se pueden reproducir tal cual.
- **Exceso de adorno:** una fuente decorativa en un informe de negocio no es una recomendación.

## 11. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *Un gráfico tiene etiquetas del eje Y muy largas y el título se ve desalineado respecto al borde izquierdo del informe. ¿Qué dos ajustes de `theme()` usarías?* `theme(plot.title.position = "plot", plot.caption.position = "plot")`. El primero alinea título y subtítulo con **todo el gráfico**, no solo con el panel; el segundo hace lo mismo con el pie. Si además quieres el pie a la izquierda: `plot.caption = element_text(hjust = 0)`. No usaría `hjust` negativo: es un parche que se rompe cuando cambia el largo de las etiquetas.
2. *El jefe quiere el título como conclusión, el periodo debajo en letra pequeña y la fuente abajo a la derecha. ¿Con qué argumentos de `labs()`? ¿Y negrita con 10 pt de espacio arriba y abajo?* `labs(title = "<conclusión>", subtitle = "<qué se mide y periodo>", caption = "<fuente y corte>")` (el pie ya va abajo a la derecha por defecto) y `theme(plot.title = element_text(face = "bold", margin = margin(10, 0, 10, 0)))`, con el orden arriba, derecha, abajo, izquierda.
3. *`font_add_google("Playfair Display", "playfair")` y `element_text(family = "playfair")`, pero el título sigue con la fuente de siempre. ¿Qué revisas primero?* (a) Que se haya ejecutado **`showtext_auto()`** antes de dibujar el gráfico (y reiniciar la sesión si cambiaste de dispositivo); (b) que la fuente se haya cargado (internet para `font_add_google()`; se comprueba con `sysfonts::font_families()`) y que el **alias** sea exactamente el mismo en `family =`, con las mismas mayúsculas y minúsculas.

## 12. Conexiones con lo ya estudiado

- **R, UD5 (Ejes):** mismas herramientas (`labs`, `theme`, `element_text`, `margin`); aquí se aplican al título, allá a los ejes. La imprecisión `label`/`labels` se repite.
- **R, UD4 (ggplot2 como librería):** `labs()` y `theme()` son capas que se suman al gráfico; `theme_set()` fija el estilo de toda la sesión.
- **Viz UD2 (contexto y narrativa):** el título dice la conclusión; el pie cita la fuente.
- **Viz UD5 y UD6:** cada gráfico necesita un título que diga qué mirar, sea treemap, red o infografía.

## 🧠 Lo que debes recordar

- `labs()` agrega título, subtítulo, pie y etiqueta; `NULL` quita lo que sobre.
- El formato vive en `theme()`: `plot.title`, `plot.subtitle`, `plot.caption` con `element_text(face, size, hjust, margin, lineheight, family)`.
- `margin(t, r, b, l)` = "trouble". `hjust`: 0 izquierda, 0,5 centro, 1 derecha.
- `plot.title.position = "plot"` alinea con todo el gráfico, no solo con el panel.
- Fuentes: `showtext` (`font_add_google` + `showtext_auto`) y `family =` en `element_text()`.
- Varias líneas: `\n` para cortar y `lineheight` para el espacio.
- Un buen título dice la conclusión; el pie dice de dónde salen los datos.

## Referencias (APA 7)

ggplot2. (s. f.). *Modify axis, legend, and plot labels (labs)*. https://ggplot2.tidyverse.org/reference/labs.html

ggplot2. (s. f.). *Theme elements (element_text, margin)*. https://ggplot2.tidyverse.org/reference/element.html

Qiu, Y. (2026). *showtext: Using fonts more easily in R graphs* (Versión 0.9-8) [Paquete de R]. CRAN. https://cran.r-project.org/web/packages/showtext/

Scherer, C. (2019, 5 de agosto). *A ggplot2 tutorial for beautiful plotting in R*. https://www.cedricscherer.com/2019/08/05/a-ggplot2-tutorial-for-beautiful-plotting-in-r/

Universidad DaVinci. (s. f.). *Títulos* [Material de la Unidad 6]. Descubrimiento de Conocimiento con Lenguaje R. LMS Universidad DaVinci.

Wickham, H. (2016). *ggplot2: Elegant graphics for data analysis* (2.ª ed.). Springer. https://doi.org/10.1007/978-3-319-24277-4

> Pendiente de confirmar: el año de `plot.title.position`, el texto de la sección de fuentes de la guía (se leyó con partes mezcladas) y las URL de la documentación de ggplot2 y de CRAN (verificadas por búsqueda, no abiertas completas).
