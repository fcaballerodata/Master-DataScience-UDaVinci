# UD04 · Ggplot2 como librería para visualización de datos en R — Descubrimiento de Conocimiento con Lenguaje R (T4)

> **Fuente:** guía académica "Unidad 4 – Ggplot2 como librería para visualización de datos en R" (LMS UDaVinci, 15 pp.). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son del curso, no de la unidad). El texto del PDF se extrajo con partes mezcladas (sobre todo las secciones 1.1 a 1.5); lo que no se leyó con claridad está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión (resumen en la sección 11). Semana 4: sin foro ni actividad práctica.
> **Sobre el código:** R **no está disponible en mi entorno de trabajo**, así que el código R **no se ejecutó**: córrelo en RStudio. Usa solo `mtcars` (incluido en R). Ver [`codigo/ggplot_capas.R`](../codigo/ggplot_capas.R).
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.
> **Alcance:** la unidad se titula ggplot2, pero la guía trata solo lo básico (un `geom_point`, la lista de componentes, Quarto y Shiny). Ejes, títulos, leyendas, colores y temas vienen en las unidades 5 a 12.

---

## 1. Resumen ejecutivo

- **RStudio:** se instala R (CRAN) y luego RStudio (Posit); tiene 4 paneles (editor, consola, entorno y archivos/gráficos/paquetes/ayuda).
- **ggplot2** construye gráficos **por capas** sumadas con `+`: datos + mapeo (`aes`) + geometría (`geom_`), y luego `stat_`, `scale_`, `coord_`, `facet_` y `theme()`.
- **Datos ordenados (*tidy data*):** una columna por variable, una fila por observación (Wickham, 2014).
- **Informes con Quarto** (sucesor de R Markdown): un documento con texto, código y resultados que se regenera.
- **Aplicaciones con Shiny:** interfaz (`ui`) + servidor (`server`) con reactividad.
- **Imprecisiones de la guía:** `geom_line()` no es línea de tendencia; falta la posición en la gramática; el ejemplo usa datos que no tenemos (sección 9).

## 2. Ruta de estudio

1. Entorno: R y RStudio
2. Datos ordenados
3. La gramática de ggplot2
4. Ejemplos en R
5. Quarto y Shiny
6. Way of Work y equivalencias
7. Imprecisiones y autoevaluación

## 📌 Aplicación profesional

- **Plataforma de domicilios:** un `.qmd` que cada lunes regenera el informe semanal de pedidos, sin pegar capturas; una app Shiny donde el equipo elige ciudad y ve la serie y la tabla.
- **Clínica veterinaria:** facetas por sede para comparar citas por mes con el mismo eje.

Para tu perfil de BI: `aes` ↔ campos Eje, Leyenda y Tamaño; `facet_` ↔ *small multiples*; `theme()` ↔ tema del informe; Quarto ↔ informe paginado reproducible; Shiny ↔ tablero con segmentadores. **Aviso:** los visuales de R y Python en Power BI se retiran en mayo de 2027 (Microsoft; ver UD3), así que para algo duradero conviene Quarto o Shiny fuera de Power BI.

---

## 3. Entorno: R y RStudio

| Elemento | Qué hay | Detalle |
|---|---|---|
| Instalación | Primero **R** (CRAN), luego **RStudio** (Posit) | Después de instalar, abre RStudio y revisa que la consola no tenga errores |
| Panel superior izquierdo | Editor de scripts | Se escribe y comenta el código |
| Panel inferior izquierdo | Consola | Se ejecuta; cuando reaparece `>`, el comando terminó |
| Panel superior derecho | Entorno | Objetos en memoria |
| Panel inferior derecho | Archivos, gráficos, paquetes, ayuda, visor | |
| Ejecutar | **Ctrl+Enter** (Cmd+Return en Mac) | Ejecuta la línea actual |

`library(tidyverse)` carga ggplot2 junto con otros paquetes; `read_csv()` importa datos.

## 4. Datos ordenados

La guía dice que ggplot2 funciona mejor con datos ordenados: **una columna por variable y una fila por observación** (definición de Wickham, 2014). Si los datos vienen "anchos" (una columna por mes), hay que pasarlos a formato largo antes de graficar (en Power Query: despivotar).

## 5. La gramática de ggplot2

La **gramática de gráficos** viene de Wilkinson; Wickham (2010) la adaptó en capas, y es la base de ggplot2. La descripción oficial del paquete dice que se proporcionan los datos, se indica cómo asignar variables a la estética y qué primitivas gráficas usar, y ggplot2 se encarga de los detalles.

| Elemento | Qué hace | Equivalente en Power BI |
|---|---|---|
| **Data** | Los datos a graficar | La tabla del modelo |
| **aes()** | Asigna variables a posición, color, tamaño, forma | Campos Eje, Leyenda, Tamaño |
| **geom_** | La forma: puntos, líneas, barras, cajas | El tipo de visual |
| **stat_** | Resúmenes estadísticos (cuantiles, curvas ajustadas, conteos) | Medidas y líneas analíticas |
| **scale_** | Cómo los datos se traducen a ejes y colores | Formato de ejes y colores |
| **coord_** | El sistema de coordenadas | Invertir ejes, etc. |
| **facet_** | Cuadrícula de gráficos | *Small multiples* |
| **theme()** | Fondo, cuadrículas, tipografía | Tema del informe |

La guía **omite la posición** (*position*), que ajusta cómo se apilan o separan los elementos (barras apiladas o lado a lado) y que Wickham (2010) incluye como parte de cada capa.

**Sintaxis:** `ggplot(data, aes(...))` y se **suma** cada capa con `+` (al final de la línea, no al inicio de la siguiente). Lo que va en `ggplot()` lo heredan todas las capas.

## 6. Ejemplos en R (no ejecutados; usan `mtcars`)

```r
library(tidyverse)

# 1. Capa base + una geometría
ggplot(mtcars, aes(x = wt, y = mpg)) + geom_point()

# 2. Tercera variable al color (DENTRO de aes: mapea una variable)
ggplot(mtcars, aes(x = wt, y = mpg, color = factor(cyl))) + geom_point()

# 3. Color fijo (FUERA de aes)
ggplot(mtcars, aes(x = wt, y = mpg)) + geom_point(color = "steelblue")

# 4. Línea de tendencia: geom_smooth (geom_line solo UNE puntos en orden de x)
ggplot(mtcars, aes(x = wt, y = mpg)) + geom_point() + geom_smooth(method = "lm")

# 5. Facetas, etiquetas y tema
ggplot(mtcars, aes(x = wt, y = mpg)) +
  geom_point() +
  facet_wrap(~ cyl) +
  labs(x = "Peso (miles de libras)", y = "Millas por galón") +
  theme_minimal()
```

Qué pasa en cada uno: el 1 es el mínimo; el 2 colorea por cilindros (`factor()` evita la escala continua); el 3 pinta todo igual; el 4 añade la recta del modelo con su banda de confianza; el 5 separa en paneles.

## 7. Informes con Quarto

Un análisis no termina con el gráfico: hay que comunicarlo. Copiar tablas y gráficos a un procesador de texto es lento y propenso a errores. La alternativa es el **informe reproducible**: un documento con texto, código y resultados que se regenera al ejecutarse. En R: **R Markdown** (`.Rmd`; Xie et al., 2018) y su sucesor **Quarto** (`.qmd`), que genera HTML, PDF o Word desde el mismo archivo y funciona también con Python y Julia.

Un documento Quarto tiene **tres partes:** una cabecera YAML (título, autor, formato), texto en Markdown (`#` para títulos) y bloques de código (*chunks*) cuyos resultados se insertan en el informe. En RStudio: *File > New File > Quarto Document*, y el botón **Render** (o `quarto render informe.qmd`). Si cambian los datos, se vuelve a generar.

## 8. Aplicaciones con Shiny

Shiny (Wickham, 2021) crea aplicaciones web interactivas sin saber HTML, CSS o JavaScript. Tiene dos componentes: la **interfaz** (`ui`: lo que ve el usuario, por ejemplo un menú) y el **servidor** (`server`: la lógica que recalcula cuando el usuario cambia un control). Es la **reactividad**.

```r
library(shiny); library(dplyr); library(ggplot2)

ui <- fluidPage(
  selectInput("cilindros", "Cilindros:", choices = sort(unique(mtcars$cyl))),
  plotOutput("grafico"),
  tableOutput("resumen")
)
server <- function(input, output) {
  datos <- reactive(filter(mtcars, cyl == input$cilindros))
  output$grafico <- renderPlot(ggplot(datos(), aes(wt, mpg)) + geom_point())
  output$resumen <- renderTable(summarise(datos(), n = n(), mpg_medio = mean(mpg)))
}
shinyApp(ui, server)
```

Es una versión simplificada de la de la guía. En `mtcars`, el consumo medio es unos 26,7 mpg con 4 cilindros, 19,7 con 6 y 15,1 con 8 (confírmalo en RStudio). Para compartirla: shinyapps.io, Posit Connect o Shiny Server.

---

## 🗺️ Way of Work — Construir un gráfico por capas y llevarlo a un informe (ggplot2)

Checklist para pasar de una tabla a un gráfico defendible y reproducible.

| Paso | Qué hago | Función en R |
|---|---|---|
| 1. Pregunta | ¿Qué quiero mostrar y a quién? | — |
| 2. Datos ordenados | Una columna por variable; pasar a largo si hace falta | `pivot_longer` |
| 3. Capa base | Datos y mapeo | `ggplot(data, aes(x, y))` |
| 4. Geometría | Elegir el geom según la pregunta | `geom_point`, `geom_line`, `geom_histogram`, `geom_boxplot` |
| 5. Mapear vs fijar | Variables dentro de `aes()`; valores fijos fuera | `aes(color = var)` vs `color = "x"` |
| 6. Refinar | Facetas, etiquetas, escalas, tema | `facet_wrap`, `labs`, `scale_`, `theme_` |
| 7. Reproducir | Pasar el código a un `.qmd` (informe) o a una app Shiny (exploración) | `quarto render`, `shinyApp` |

**Aviso:** `geom_line` une puntos en el orden de x; para una tendencia usa `geom_smooth`.

---

## 9. Imprecisiones de la guía

- **`geom_line()` ≠ línea de tendencia.** La guía dice "líneas de tendencia, series de tiempo"; `geom_line()` une los puntos en orden de x (series de tiempo). La tendencia es `geom_smooth()`.
- **`aes()` vs fuera de `aes()`:** poner un color fijo dentro de `aes()` crea una leyenda inútil.
- **Gramática incompleta:** la lista de la guía omite la posición.
- **Ejemplo sin datos:** `read_csv("data/IR_table1.csv")` y las variables `shannon` y `evenness_camargo` son de un estudio cuyo archivo no tenemos: no se puede reproducir.
- **Pipe `|>`:** el pipe nativo exige R ≥ 4.1 **[verificar con `R.version.string`]**.
- **Detalles del texto de las secciones 1.1 a 1.5 y la Bibliografía de artículos** no se leen con claridad en el PDF **[verificar]**.

## 10. Equivalencias R · Python · Power BI *(complemento)*

| Tarea | R | Python | Power BI |
|---|---|---|---|
| Dispersión | `geom_point` | `plt.scatter` | Visual Dispersión |
| Tendencia | `geom_smooth(method = "lm")` | `np.polyfit` + `plt.plot` | Línea de tendencia del visual |
| Paneles | `facet_wrap(~ var)` | `plt.subplots` | *Small multiples* |
| Informe reproducible | Quarto (`.qmd`) | Quarto o notebooks | Informe paginado |
| App interactiva | Shiny | (no tratado aquí) | Tablero con segmentadores |

`plotnine` implementa la misma gramática en Python **[verificar antes de usarlo en una entrega]**.

## 11. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *Evolución mensual por ciudad en paneles separados.* `ggplot(pedidos, aes(x = mes, y = n_pedidos)) + geom_line() + facet_wrap(~ ciudad)`. En `aes()` van `mes` (x) y `n_pedidos` (y); `facet_wrap(~ ciudad)` separa los paneles. Se usa `geom_line()` porque es una serie de tiempo; los datos deben estar en formato largo y `mes` como fecha o factor ordenado.
2. *`geom_point(color = "red")` vs `aes(color = ciudad)` vs `aes(color = "red")`.* El primero **fija** un valor: todos rojos, sin leyenda. El segundo **mapea** una variable: un color por ciudad, con leyenda. El tercero trata `"red"` como un dato (una categoría con un solo valor): pinta con la paleta por defecto, no en rojo, y añade una leyenda "red".
3. *Informe semanal y vista por gerente.* Informe sin copiar y pegar: **Quarto** (`.qmd`), que se regenera al darle *Render*. Que cada gerente elija su ciudad: **Shiny**, con `ui` y `server` que recalcula la salida. El informe es un documento que se regenera; la app es interactiva y corre en un servidor.

## 🧠 Lo que debes recordar

- ggplot2 = gráfico por capas: **data + aes + geom**, y luego scale, stat, coord, facet y theme.
- Las capas se suman con `+`; lo de `ggplot()` lo heredan todas.
- Datos ordenados: una columna por variable, una fila por observación.
- `geom_line` une puntos; `geom_smooth` ajusta tendencia.
- Dentro de `aes()` mapeas variables; fuera, fijas un valor.
- Quarto = informe reproducible; Shiny = app interactiva (ui + server).

## Referencias (APA 7)

Wickham, H. (2010). A layered grammar of graphics. *Journal of Computational and Graphical Statistics, 19*(1), 3–28. https://doi.org/10.1198/jcgs.2009.07098

Wickham, H. (2014). Tidy data. *Journal of Statistical Software, 59*(10), 1–23. https://doi.org/10.18637/jss.v059.i10

Wickham, H. (2016). *ggplot2: Elegant graphics for data analysis* (2.ª ed.). Springer. https://doi.org/10.1007/978-3-319-24277-4

Wickham, H. (2021). *Mastering Shiny*. O'Reilly Media.

Wickham, H., Navarro, D., y Pedersen, T. L. (s. f.). *ggplot2: Elegant graphics for data analysis* (3.ª ed.). https://ggplot2-book.org/

Wilkinson, L. (2005). *The grammar of graphics* (2.ª ed.). Springer.

Xie, Y., Allaire, J. J., y Grolemund, G. (2018). *R Markdown: The definitive guide*. Chapman & Hall/CRC.

> Wilkinson (2005): año de la 2.ª edición citada por Wickham (2010); confirma antes de usarla en una entrega. Los títulos de la bibliografía de artículos de la asignatura no se leyeron con claridad en el PDF **[verificar]**.
