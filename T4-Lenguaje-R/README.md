# 📊 Descubrimiento de Conocimiento con Lenguaje R

**Trimestre 4 — Universidad DaVinci**
📅 Diciembre 2026 – Febrero 2027 | 10 semanas | 12 Unidades Didácticas

---

## 📋 Descripción

Asignatura enfocada en el uso del lenguaje R como herramienta para el descubrimiento de conocimiento: desde su uso con datos masivos (incluida su integración con Hadoop) y el pre-procesamiento, hasta el análisis de los datos y la construcción de gráficos con ggplot2 (ejes, títulos, leyendas, fondos, colores, temas, líneas y coordenadas).

---

## 🗺️ Temario

| Unidad | Tema | Notebook | Semana |
|---|---|---|---|
| UD1 | R como herramienta para big data | [Ver](./notebooks/UD01-R-Herramienta-Big-Data.md) ✅ | S1 |
| UD2 | Pre-procesamiento y procesamiento | [Ver](./notebooks/UD02-Pre-procesamiento-Procesamiento.md) ✅ | S2 |
| UD3 | Análisis de los datos | [Ver](./notebooks/UD03-Analisis-Datos.md) ✅ | S3 |
| UD4 | Ggplot2 como librería | [Ver](./notebooks/UD04-Ggplot2-Libreria.md) ✅ | S4 |
| UD5 | Ejes | [Ver](./notebooks/UD05-Ejes.md) ✅ | S5 |
| UD6 | Títulos | [Ver](./notebooks/UD06-Titulos.md) ✅ | S6 |
| UD7 | Leyendas | [Ver](./notebooks/UD07-Leyendas.md) ✅ | S7 |
| UD8 | Fondos y líneas de cuadrícula | ⏳ Pendiente | S8 |
| UD9 | Colores | ⏳ Pendiente | S9 |
| UD10 | Temas | ⏳ Pendiente | S10 |
| UD11 | Líneas | ⏳ Pendiente | S10 |
| UD12 | Coordenadas | ⏳ Pendiente | S10 |

> ℹ️ El temario del campus tiene **12 unidades** (UD1–UD12). La distribución por semana es la planeada en mi cronograma; las unidades UD10–UD12 se agrupan en la semana 10.

---

## 🛠️ Actividades Prácticas

| Actividad | Cubre | Semana (tentativa) | Archivo |
|---|---|---|---|
| Actividad Práctica 1 | R como herramienta Big Data (tema de la Unidad 1) | S5 | [Ver](./actividades/Actividad-Practica-1-R-Herramienta-Big-Data.md) ✅ |
| Actividad Práctica 2 | por confirmar | S9 | ⏳ Pendiente |

> ⚠️ La asignatura no tiene foros de discusión; las semanas 6 y 7 no tuvieron actividad práctica. Las semanas de las actividades y del examen son **tentativas**: se confirman en el campus.

---

## 💻 Código y Way of Work

| Recurso | Descripción |
|---|---|
| [Exploración y regresión simple en R](./notebooks/UD01-R-Herramienta-Big-Data.md#️-way-of-work--exploración-y-regresión-simple-en-r) | 7 pasos: importar y verificar → tipos y faltantes → resumir → graficar → relacionar → modelar → validar y comunicar |
| [Limpiar y comparar dos grupos en R](./notebooks/UD02-Pre-procesamiento-Procesamiento.md#️-way-of-work--limpiar-y-comparar-dos-grupos-en-r) | 7 pasos: pregunta (H0/H1/α) → importar y revisar → limpiar → describir y graficar → verificar supuestos → contrastar → interpretar |
| [De relaciones a comunidades y a una figura](./notebooks/UD03-Analisis-Datos.md#️-way-of-work--de-relaciones-a-comunidades-y-a-una-figura) | 7 pasos: pregunta → aristas → construir y revisar → métricas → comunidades → comparar algoritmos → presentar |
| [Construir un gráfico por capas y llevarlo a un informe (ggplot2)](./notebooks/UD04-Ggplot2-Libreria.md#️-way-of-work--construir-un-gráfico-por-capas-y-llevarlo-a-un-informe-ggplot2) | 7 pasos: pregunta → datos ordenados → capa base → geometría → mapear vs fijar → refinar → reproducir (Quarto o Shiny) |
| [Dar a un gráfico ejes honestos y legibles (ggplot2)](./notebooks/UD05-Ejes.md#️-way-of-work--dar-a-un-gráfico-ejes-honestos-y-legibles-ggplot2) | 7 pasos: qué mide cada eje → tipo de gráfico y origen → acercar sin perder datos → etiquetas legibles → espacio y estética → formato de etiquetas → revisar |
| [`ggplot_capas.R`](./codigo/ggplot_capas.R) | Ejemplos de capas con `mtcars` (**no ejecutado**: correr en RStudio) |
| [`red_toy_comunidades.py`](./codigo/red_toy_comunidades.py) · [Figura](./img/red_comunidades.png) | Réplica en Python de la red de juguete de UD3 (verifica cifras y dibuja la red por comunidades) |
| [`ejes_ggplot.R`](./codigo/ejes_ggplot.R) | Ejemplos de ejes con `airquality` (**no ejecutado**: correr en RStudio) |
| [`ejes_limits_vs_zoom.py`](./codigo/ejes_limits_vs_zoom.py) · [Figura](./img/limits_vs_zoom.png) | Réplica en Python (datos inventados) de la diferencia entre `ylim()` (elimina datos) y `coord_cartesian()` (zoom) |
| [Poner títulos claros, bien ubicados y consistentes (ggplot2)](./notebooks/UD06-Titulos.md#️-way-of-work--poner-títulos-claros-bien-ubicados-y-consistentes-ggplot2) | 7 pasos: qué debe entender quien lo mira → subtítulo y pie → etiqueta de figura → jerarquía visual → posición → fuente y consistencia → revisar |
| [`titulos_ggplot.R`](./codigo/titulos_ggplot.R) | Ejemplos de títulos con `airquality` (**no ejecutado**: correr en RStudio) |
| [`titulos_panel_vs_plot.py`](./codigo/titulos_panel_vs_plot.py) · [Figura](./img/titulos_panel_vs_plot.png) | Ilustración en Python (datos inventados) del título alineado al panel frente al gráfico completo y del interlineado |
| [Dar a un gráfico una leyenda clara y bien ubicada (ggplot2)](./notebooks/UD07-Leyendas.md#️-way-of-work--dar-a-un-gráfico-una-leyenda-clara-y-bien-ubicada-ggplot2) | 7 pasos: ¿la necesito? → título → posición → orden y etiquetas por nombre → símbolos → capas fuera de la leyenda → revisar |
| [`leyendas_ggplot.R`](./codigo/leyendas_ggplot.R) | Las 14 tareas de leyendas con `airquality` (**no ejecutado**: correr en RStudio) |
| [`leyendas_ilustracion.py`](./codigo/leyendas_ilustracion.py) · [Figura](./img/leyendas_ilustracion.png) | Ilustración en Python (datos inventados) de la posición de la leyenda, el tamaño de los símbolos, la leyenda manual y las etiquetas por posición tras reordenar |
| [Equivalencias R · SQL · DAX](./notebooks/UD01-R-Herramienta-Big-Data.md#12-aplicación-en-bi-r-frente-a-sql-y-dax) | Tabla de traducción de tareas frecuentes para análisis de BI |
| [Equivalencias de limpieza y estadística (R · SQL · DAX)](./notebooks/UD02-Pre-procesamiento-Procesamiento.md#7-equivalencias-r--sql--dax-complemento) | Limpieza, muestreo, medias y tendencia en las tres herramientas |

> ℹ️ El código R de los notebooks se escribe y revisa aquí, pero **se ejecuta en RStudio**; las cifras de los ejemplos numéricos de UD1 a UD3 y de UD5 se verificaron replicándolas en Python.

---

## 📊 Evaluación

| Componente | Peso |
|---|---|
| Autoevaluaciones (12) | 30% |
| Actividades prácticas (2) | 40% |
| Examen Final | 30% |

*Pesos tomados de mi cronograma del trimestre; confirmar en el campus.*

---

## 🛠️ Stack utilizado

![R](https://img.shields.io/badge/R-276DC3?style=flat&logo=r&logoColor=white)
![Hadoop](https://img.shields.io/badge/Hadoop-66CCFF?style=flat&logo=apache&logoColor=black)
