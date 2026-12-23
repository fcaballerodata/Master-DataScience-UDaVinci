# UD05 · Ejes en ggplot2 — Descubrimiento de Conocimiento con Lenguaje R (T4)

> **Fuente:** guía académica "Unidad 5 – Ejes" (LMS UDaVinci, 25 pp.). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son del curso, no de la unidad) y no aportan material específico de ejes. El PDF trae el código mezclado en varios bloques, pero se reconstruye.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión (sección 10). Semana 5: con **Actividad Práctica 1** (sobre el tema de la **Unidad 1**; ver [`actividades/Actividad-Practica-1-R-Herramienta-Big-Data.md`](../actividades/Actividad-Practica-1-R-Herramienta-Big-Data.md)); sin foro (la asignatura no tiene foros).
> **Sobre el código:** R **no está disponible en mi entorno de trabajo**, así que el código R **no se ejecutó**: córrelo en RStudio. Usa solo `airquality` (incluido en R). Ver [`codigo/ejes_ggplot.R`](../codigo/ejes_ggplot.R). Lo que sí se ejecutó es la **réplica en Python** de la diferencia entre limitar y hacer zoom: [`codigo/ejes_limits_vs_zoom.py`](../codigo/ejes_limits_vs_zoom.py).
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.
> **Aviso de autoría:** el material de la guía es una adaptación de un tutorial público: el código (con el dataset `chic` y colores como `firebrick`) coincide con el tutorial de Scherer (2019), que a su vez parte de la hoja de referencia de Zev Ross. Si usas esas ideas en una entrega, cita a Scherer. El dataset `chic` no lo tenemos, así que uso `airquality`, que tiene `Temp` en °F y `Ozone` en ppb, igual que el ejemplo de la guía.

---

## 1. Resumen ejecutivo

- Los ejes son la "regla" del gráfico: se les pone un **título claro y con unidades**, se les da un buen aspecto, se **recortan** para ver de cerca y se decide **dónde empiezan**, sin deformar lo que dicen los datos.
- **Títulos:** `labs(x = , y = )`. **Estética y espacios:** `theme()` con `element_text()` y `margin()`. **Borrar:** `element_blank()` (elementos) y `NULL` (títulos).
- **Lo que más importa:** `ylim()` y `limits` **eliminan datos**; `coord_cartesian()` solo **acerca la vista**.
- **Origen del eje:** `expand_limits()` o `coord_cartesian(xlim = c(0, NA))`. En **barras** el eje parte de cero; en puntos o líneas puede no hacerlo, pero hay que decirlo.
- **Misma escala en ambos ejes:** `coord_fixed()` o `coord_equal()`.
- **Imprecisiones de la guía:** compara `coord_cartesian` con `ylim` como si fueran similares; invierte `vjust` (0 = arriba); usa `label` en vez de `labels` (sección 9).

## 2. Ruta de estudio

1. Títulos de eje (`labs`)
2. Estética y espacio de los títulos y del texto (`theme`)
3. Quitar texto, marcas y títulos
4. Limitar el eje: eliminar frente a acercar
5. Empezar en el origen y misma escala
6. Formatear etiquetas
7. Way of Work, imprecisiones y autoevaluación

## 📌 Aplicación profesional

- **Plataforma de domicilios:** el eje Y de pedidos por semana debe decir "Pedidos" (y no `n_ped`); las fechas del eje X se rotan si son largas; para un gráfico de **barras** el eje empieza en 0.
- **Clínica veterinaria:** si quieres ver de cerca las citas entre 20 y 50 sin alterar el promedio, usa `coord_cartesian`, no `ylim`.
- **Power BI:** equivale a *Formato > Eje X/Y*: título, tamaño, rotación, **inicio del eje** (mínimo y máximo) y formato de etiquetas. La conexión con **Viz UD2** es directa: un eje que no empieza en cero en barras exagera las diferencias.

---

## 3. Títulos de los ejes

| Tarea | Cómo (ggplot2) | Idea clave |
|---|---|---|
| **Cambiar títulos de eje** | `labs(x = "...", y = "...")` o `xlab()` / `ylab()` | Escribe el nombre **con unidades** |
| **Separar el título del eje** | `theme(axis.title.x = element_text(margin = margin(t = 10)))` | `margin(t, r, b, l)` = arriba, derecha, abajo, izquierda (la guía usa una regla mnemotécnica con esas letras) |
| **Estética de títulos** | `axis.title.x`, `axis.title.y` con `element_text(size, color, face)` | `face`: `"bold"`, `"italic"`, `"bold.italic"` |
| **Estética de los números** | `axis.text`, `axis.text.x`, `axis.text.y` | Mismo `element_text()` |
| **Rotar texto** | `element_text(angle = 50, hjust = 1, vjust = 1)` | Útil con etiquetas largas |
| **Quitar texto y marcas** | `axis.text.y = element_blank()`, `axis.ticks.y = element_blank()` | `element_blank()` borra un elemento del tema |
| **Quitar el título** | `labs(x = NULL)` | `NULL` elimina el título **y** su espacio; `""` deja el espacio vacío |

**`hjust` y `vjust`:** `hjust` es la justificación horizontal (0 = izquierda, 1 = derecha) y `vjust` la vertical (**0 = abajo, 1 = arriba**), según la referencia de *R Graphics Cookbook* (Chang, 2018). Con etiquetas rotadas, `hjust = 1` y `vjust = 1` las alinean contra la marca. Para separar el **título** del eje de los números no sirve `vjust`: usa `margin()`.

## 4. Limitar el eje: la diferencia que más importa

| Función | Qué hace con los datos | Efecto en medias, medianas, cajas y curvas |
|---|---|---|
| `ylim()` o `scale_y_continuous(limits = )` | **Elimina** los valores fuera del rango (los convierte en `NA`) | **Cambian**, porque las capas se calculan sin esos datos |
| `coord_cartesian(ylim = )` | **No toca** los datos: solo hace zoom, como una lupa | **No cambian** |

Poner límites en una escala convierte en `NA` todos los valores fuera del rango, y esos puntos salen de los cálculos de las capas. R solo lo avisa con un mensaje en la consola (tipo `Removed 3 rows containing ...`), no en el gráfico.

### 4.1 Ejemplo numérico (11 valores inventados; verificado en Python)

Datos: 12, 18, 22, 25, 30, 34, 41, 47, 52, 88, 95.

| | Valores usados | Mediana | Media | Q1 | Q3 |
|---|---|---|---|---|---|
| Datos completos (o con zoom) | 11 | **34,0** | 42,18 | 23,5 | 49,5 |
| Eje limitado a 0–50 con `ylim` | 8 (se pierden 3) | **27,5** | 28,63 | 21,0 | 35,75 |

Con `ylim` la mediana baja de 34 a 27,5 sin avisarte en el gráfico. En un **boxplot**, la caja se calcula con los 8 datos que quedaron, no con los 11; con `coord_cartesian` la caja sigue siendo la de los 11.

![Limitar con ylim frente a hacer zoom](../img/limits_vs_zoom.png)

*(Datos inventados; generado por `codigo/ejes_limits_vs_zoom.py`.)*

## 5. Empezar en el origen y usar la misma escala

- **`expand_limits(x = 0, y = 0)`** amplía el rango para incluir el 0. Funciona si el recorte vino de los datos; **no pisa** un límite fijado con `ylim(80, 100)` o con `coord_cartesian(ylim = c(80, 100))`. En ese caso usa `coord_cartesian(ylim = c(0, NA))`.
- **`coord_fixed(ratio = 1)`** (o `coord_equal()`) hace que una unidad de x mida lo mismo que una de y; útil cuando las dos variables comparten unidad.
- **Cuándo no hace falta el cero:** en **puntos y líneas** lo que importa es la posición o la tendencia, no la longitud. Aun así, conviene dejar claro que el eje está recortado.

## 6. Formatear las etiquetas

`scale_y_continuous(labels = function(x) paste(x, "°F"))` agrega unidades sin tocar los datos. El argumento correcto es `labels` (la guía escribe `label`, que funciona por coincidencia parcial). Para el símbolo de grado, `labs(y = "Temperatura (°F)")` basta; el código de la guía con `expression(paste(...))` salió mezclado en el PDF **[verificar]**.

## 7. Ejemplos en R (no ejecutados; usan `airquality`)

```r
library(tidyverse)

base <- ggplot(airquality, aes(x = Temp, y = Ozone)) +
  geom_point(color = "firebrick")

# 1. Títulos con unidades
base + labs(x = "Temperatura (°F)", y = "Ozono (ppb)")

# 2. Espacio entre título y números + estética
base +
  labs(x = "Temperatura (°F)", y = "Ozono (ppb)") +
  theme(axis.title.x = element_text(margin = margin(t = 10), size = 14),
        axis.title.y = element_text(margin = margin(r = 10), size = 14, face = "bold"))

# 3. Rotar etiquetas
base + theme(axis.text.x = element_text(angle = 50, hjust = 1, vjust = 1))

# 4. Limitar el eje: ELIMINA datos vs solo ACERCA
base + ylim(c(0, 50))                    # quita puntos y avisa en consola
base + coord_cartesian(ylim = c(0, 50))  # solo zoom

# 5. Forzar el origen
base + expand_limits(x = 0, y = 0)

# 6. Misma escala en ambos ejes
ggplot(airquality, aes(Temp, Temp + rnorm(nrow(airquality), sd = 5))) +
  geom_point() + coord_fixed()

# 7. Formatear etiquetas con una función (sin tocar los datos)
base + scale_y_continuous(labels = function(x) paste(x, "ppb"))
```

Qué pasa en cada uno: el 1 pone unidades; el 2 separa y destaca los títulos; el 3 inclina las etiquetas; el 4 muestra la diferencia entre eliminar y acercar; el 5 incluye el 0; el 6 hace que una unidad mida lo mismo en x e y; el 7 agrega "ppb" solo a lo que se ve. El archivo completo está en [`codigo/ejes_ggplot.R`](../codigo/ejes_ggplot.R).

---

## 🗺️ Way of Work — Dar a un gráfico ejes honestos y legibles (ggplot2)

Checklist para que los ejes no engañen ni estorben.

| Paso | Qué hago | Función en R |
|---|---|---|
| 1. ¿Qué mide cada eje? | Título claro y con unidades; sin nombres de columna | `labs(x, y)` |
| 2. Tipo de gráfico y origen | Barras: el eje parte de 0; puntos y líneas: puede no partir de 0, pero lo digo | `expand_limits()` |
| 3. Acercar sin perder datos | Para ver de cerca uso zoom, no límites de escala | `coord_cartesian(ylim = )` |
| 4. Etiquetas legibles | Si se superponen, las roto o volteo el gráfico | `element_text(angle, hjust, vjust)` · `coord_flip()` |
| 5. Espacio y estética | Separo el título de los números; ajusto tamaño y negrita | `element_text(margin = margin())` |
| 6. Formato de las etiquetas | Unidades o separadores sin tocar los datos | `scale_*_continuous(labels = )` |
| 7. Revisar | ¿Hubo un aviso `Removed ... rows` en la consola? ¿Cambió una mediana o una caja? | Consola de R |

**Aviso:** un recorte con `ylim()` cambia medias, cajas y curvas sin que se note en el gráfico.

---

## 8. Equivalencias R · Python · Power BI *(complemento)*

| Tarea | R (ggplot2) | Python (matplotlib) | Power BI |
|---|---|---|---|
| Título de eje | `labs(x, y)` | `ax.set_xlabel`, `ax.set_ylabel` | Formato > Eje > Título |
| Zoom sin perder datos | `coord_cartesian(ylim = )` | `ax.set_ylim(...)` | Mínimo y máximo del eje |
| Rotar etiquetas | `element_text(angle = 50)` | `ax.tick_params(axis="x", rotation=50)` | Ángulo de las etiquetas |
| Misma escala | `coord_fixed()` | `ax.set_aspect("equal")` | (no equivalente directo) |
| Formato de etiquetas | `scale_y_continuous(labels = )` | `FuncFormatter` | Formato de la etiqueta de datos |

En matplotlib, `set_ylim` es un **zoom** (no elimina datos); el equivalente de `ylim()` de ggplot2 sería **filtrar el DataFrame** antes de graficar.

## 9. Imprecisiones de la guía

- **`coord_cartesian` ≠ `ylim`.** La guía dice que `coord_cartesian` "es similar a `ylim`". No: `xlim()` y `ylim()` son atajos para los límites de las escalas, y por defecto los valores fuera de ellos se reemplazan con `NA`; es el zoom (`coord_cartesian`) el que no pierde datos.
- **`vjust`: 0 = abajo, 1 = arriba.** La guía dice "0 = arriba, 1 = abajo". La referencia de *R Graphics Cookbook* dice vjust: 0 = abajo, 0,5 = centro, 1 = arriba.
- **`vjust` en títulos de eje puede no hacer nada;** para espaciar, usa `margin()` (como el ejemplo final de la guía).
- **`labs(y = NULL)` vs `""`:** son distintos; `NULL` libera el espacio.
- **Recortar por motivos estéticos:** si quitas datos con `ylim`, cambias medias, cajas y curvas sin que se note. Si el recorte es solo visual, usa `coord_cartesian`.
- **Ejes que no empiezan en cero:** en barras, siempre desde 0; en puntos o líneas puede no hacerlo, pero indícalo.
- **`label =` en `scale_y_continuous`:** el argumento correcto es `labels`.
- **Símbolo de grado:** el código de la guía para `°F` salió mezclado en el PDF **[verificar]**.
- **Ejemplos con `chic`:** los datasets de la guía no los tenemos; no se pueden reproducir tal cual.
- **La actividad práctica de esta semana no está en la guía de la unidad:** se pide aparte en el campus.

## 10. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *Ver de cerca los pedidos entre 20 y 50 en un boxplot sin alterar la mediana: `ylim(20, 50)` o `coord_cartesian(ylim = c(20, 50))`.* **`coord_cartesian`**, porque hace zoom y conserva los datos; `ylim` recorta la información. Detalle que lo completa: con `ylim` en un boxplot, la caja se calcula solo con los datos que quedan, por eso cambia la mediana y no solo la vista.
2. *Etiquetas largas del eje X superpuestas y título del eje Y pegado a los números.* Para las etiquetas: rotarlas con `theme(axis.text.x = element_text(angle = 50, hjust = 1, vjust = 1))` o voltear el gráfico con `coord_flip()`. Para el título del eje Y: `theme(axis.title.y = element_text(margin = margin(r = 10)))`. **`labs()` no arregla etiquetas superpuestas**, porque solo cambia el texto del título.
3. *Gráfico de barras con el eje Y empezando en 80 "para resaltar la diferencia".* Un eje que no parte de cero **exagera las diferencias** en barras, donde lo que se compara es la longitud. Se corrige con `expand_limits(y = 0)` si el recorte vino de los datos; si alguien fijó el límite con `ylim(80, 100)` o con `coord_cartesian(ylim = c(80, 100))`, hay que quitarlo o usar `coord_cartesian(ylim = c(0, NA))`. **Puntos o líneas** sí permiten no empezar en cero, porque importa la posición o la tendencia, aunque conviene indicar que el eje está recortado.

## 11. Conexiones con lo ya estudiado

- **Viz UD2 (precisión):** el eje que no parte de cero en barras; la escala del eje como parte de la honestidad del gráfico.
- **R, UD4 (ggplot2 como librería):** las capas `scale_`, `coord_` y `theme()` que aquí se usan para ajustar los ejes.
- **R, UD2 (pre-procesamiento):** si un valor atípico te obliga a recortar el eje, primero decide qué hacer con el dato; no lo escondas con `ylim`.
- **ADME (T2):** mediana, media y cuartiles; la réplica muestra cómo cambian al quitar datos.

## 🧠 Lo que debes recordar

- Títulos de eje claros y con unidades: `labs()`; estética y espacios con `theme()` + `element_text()`/`margin()`.
- `element_blank()` borra un elemento; `NULL` borra un título.
- **`ylim`/`limits` eliminan datos; `coord_cartesian` solo hace zoom.**
- Para empezar en el origen: `expand_limits()` o `coord_cartesian(xlim = c(0, NA))`.
- `coord_fixed()` iguala la longitud de las unidades de ambos ejes.
- `vjust`: 0 = abajo, 1 = arriba.
- En barras, el eje parte de cero.

## Referencias (APA 7)

Chang, W. (2018). *R graphics cookbook: Practical recipes for visualizing data* (2.ª ed.). O'Reilly Media.

ggplot2. (s. f.). *coord_cartesian*. https://ggplot2.tidyverse.org/reference/coord_cartesian.html

Scherer, C. (2019, 5 de agosto). *A ggplot2 tutorial for beautiful plotting in R*. https://www.cedricscherer.com/2019/08/05/a-ggplot2-tutorial-for-beautiful-plotting-in-r/

Universidad DaVinci. (s. f.). *Ejes* [Material de la Unidad 5]. Descubrimiento de Conocimiento con Lenguaje R. LMS Universidad DaVinci.

Wickham, H. (2016). *ggplot2: Elegant graphics for data analysis* (2.ª ed.). Springer. https://doi.org/10.1007/978-3-319-24277-4

> Confirma la edición de Chang (2018) antes de usarla en una entrega. Los títulos de la bibliografía de artículos de la asignatura no se leyeron con claridad en el PDF **[verificar]**.
