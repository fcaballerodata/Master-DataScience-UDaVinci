# 🎨 Presentación y Visualización de Datos

**Trimestre 4 — Universidad DaVinci**
📅 Diciembre 2026 – Febrero 2027 | 10 semanas | 10 Unidades Didácticas

---

## 📋 Descripción

Asignatura enfocada en los conceptos, las características y los elementos gráficos de la visualización de datos (tablas, barras, líneas, circulares, dispersión, burbujas, mapas, treemaps, infografías), el análisis de datos y las herramientas tecnológicas para analizarlos y presentarlos.

---

## 🗺️ Temario

| Unidad | Tema | Notebook | Semana |
|---|---|---|---|
| UD1 | Conceptos generales | [Ver](./notebooks/UD01-Conceptos-Generales.md) ✅ | S1 |
| UD2 | Características de la visualización | [Ver](./notebooks/UD02-Caracteristicas-Visualizacion.md) ✅ | S2 |
| UD3 | Elementos gráficos I | [Ver](./notebooks/UD03-Elementos-Graficos-I.md) ✅ | S3 |
| UD4 | Elementos gráficos II | [Ver](./notebooks/UD04-Elementos-Graficos-II.md) ✅ | S4 |
| UD5 | Elementos gráficos III | [Ver](./notebooks/UD05-Elementos-Graficos-III.md) ✅ | S5 |
| UD6 | Elementos gráficos IV | [Ver](./notebooks/UD06-Elementos-Graficos-IV.md) ✅ | S6 |
| UD7 | Análisis de datos | [Ver](./notebooks/UD07-Analisis-de-Datos.md) ✅ | S7 |
| UD8 | Herramientas para análisis de datos | ⏳ Pendiente | S8 |
| UD9 | Herramientas tecnológicas I | ⏳ Pendiente | S9 |
| UD10 | Herramientas tecnológicas II | ⏳ Pendiente | S10 |

---

## 📝 Foros Académicos

| Foro | Tema | Semana (tentativa) | Archivo |
|---|---|---|---|
| Foro 1 | Foro 1 - Htas Tecnologícas 1 | S4 | [Ver](./foros/Foro1-Herramientas-Tecnologicas.md) ✅ |
| Foro 2 | por confirmar | S9 | ⏳ Pendiente |

---

## 🛠️ Actividades Prácticas

| Actividad | Cubre | Semana (tentativa) | Archivo |
|---|---|---|---|
| Actividad Práctica 1 | La visualización de datos (presentación e infografía) | S5 | [Ver](./actividades/Actividad-Practica-1-Visualizacion-de-Datos.md) ✅ |
| Actividad Práctica 2 | por confirmar | S8 | ⏳ Pendiente |

> ⚠️ Las semanas de foros, actividades y examen son **tentativas**: se confirman en el campus. Las semanas 6 y 7 no tuvieron foro ni actividad práctica.

---

## 💻 Código y Way of Work

| Recurso | Descripción |
|---|---|
| [Revisar un gráfico antes de publicarlo](./notebooks/UD01-Conceptos-Generales.md#️-way-of-work--revisar-un-gráfico-antes-de-publicarlo) | 7 pasos: decisión → datos y calidad → tipo de gráfico → ejes honestos → quitar chartjunk → ordenar y etiquetar → título y fuente |
| [Elegir el gráfico según el objetivo y el mensaje](./notebooks/UD02-Caracteristicas-Visualizacion.md#️-way-of-work--elegir-el-gráfico-según-el-objetivo-y-el-mensaje) | 7 pasos: objetivo → audiencia y decisión → mensaje → tipo de resultado → precisión → sencillez y relevancia → interactividad y contexto |
| [Graficar antes de resumir (dos variables)](./notebooks/UD03-Elementos-Graficos-I.md#️-way-of-work--graficar-antes-de-resumir-dos-variables) | 7 pasos: pregunta → dispersión → revisar la forma → resumir → revisar atípicos → elegir el elemento → comunicar |
| [`anscombe_y_apiladas.py`](./codigo/anscombe_y_apiladas.py) | Genera el cuarteto de Anscombe y el contraste líneas vs áreas apiladas (datos inventados) |
| [Figura: Anscombe](./img/anscombe.png) · [Figura: líneas vs áreas apiladas](./img/lineas_vs_areas_apiladas.png) | Resultado del script |
| [Elegir y revisar un gráfico específico (histograma, bala o mapa)](./notebooks/UD04-Elementos-Graficos-II.md#️-way-of-work--elegir-y-revisar-un-gráfico-específico-histograma-bala-o-mapa) | 7 pasos: pregunta → tipo de variable → dato correcto → parámetros → escala honesta → contexto → revisar |
| [`histograma_y_bala.py`](./codigo/histograma_y_bala.py) | Genera con datos inventados el histograma con distinto número de clases y un gráfico de bala |
| [Figura: histograma por clases](./img/histograma_clases.png) · [Figura: gráfico de bala](./img/grafico_bala.png) | Resultado del script |
| [`explorar_vs_comunicar.py`](./codigo/explorar_vs_comunicar.py) | Genera con datos inventados el contraste explorar vs comunicar y barras vs pastel |
| [Figura: explorar vs comunicar](./img/explorar_vs_comunicar.png) · [Figura: barras vs pastel](./img/barras_vs_pastel.png) | Resultado del script |
| [Elegir y calibrar un gráfico alternativo (calor, resaltado, árbol o velas)](./notebooks/UD05-Elementos-Graficos-III.md#️-way-of-work--elegir-y-calibrar-un-gráfico-alternativo-calor-resaltado-árbol-o-velas) | 7 pasos: pregunta → ¿necesito el número? → escala de color → aclarar qué árbol → comparar áreas con cuidado → velas: describir, no predecir → contexto |
| [`elementos_graficos_iii.py`](./codigo/elementos_graficos_iii.py) | Genera con datos inventados el mapa de calor, la tabla de resaltado, el treemap y las velas, y verifica las cifras del árbol de probabilidad |
| [Figura: mapa de calor](./img/mapa_calor_pedidos.png) · [Figura: tabla de resaltado](./img/tabla_resaltado.png) · [Figura: treemap](./img/treemap_categorias.png) · [Figura: velas](./img/velas_insumo.png) | Resultado del script |
| [`chartjunk_vs_claro.py`](./codigo/chartjunk_vs_claro.py) | Genera con datos inventados la comparación pastel con chartjunk vs barras ordenadas, y eje truncado vs eje desde cero |
| [Figura: chartjunk vs claro](./img/chartjunk_vs_claro.png) · [Figura: eje truncado vs cero](./img/eje_truncado_vs_cero.png) | Resultado del script |
| [Elegir el gráfico para jerarquía, relaciones, texto o historia](./notebooks/UD06-Elementos-Graficos-IV.md#️-way-of-work--elegir-el-gráfico-para-jerarquía-relaciones-texto-o-historia) | 7 pasos: pregunta → jerarquía: treemap → relaciones: red → texto: conteo por tema → historia: infografía → precisión → contexto |
| [`elementos_graficos_iv.py`](./codigo/elementos_graficos_iv.py) | Genera con datos inventados el treemap de dos niveles, la red de seis clientes y la nube de palabras frente a barras por tema, y verifica las cifras |
| [Figura: treemap jerárquico](./img/treemap_jerarquico.png) · [Figura: red de clientes](./img/red_clientes.png) · [Figura: nube vs barras](./img/nube_vs_barras.png) | Resultado del script |
| [Elegir el tipo de análisis y el gráfico que responde la pregunta](./notebooks/UD07-Analisis-de-Datos.md#️-way-of-work--elegir-el-tipo-de-análisis-y-el-gráfico-que-responde-la-pregunta) | 7 pasos: pregunta → tipo → datos → descriptivo → diagnóstico → predictivo o prescriptivo (con backtest y rango) → comunicar |
| [`analisis_de_datos_ejemplos.py`](./codigo/analisis_de_datos_ejemplos.py) | Con datos inventados: tabla de frecuencias, descriptivo, diagnóstico, tendencia con backtest y programación lineal; verifica las cifras |
| [Figura: cuatro tipos de análisis](./img/analisis_cuatro_tipos.png) | Resultado del script |

---

## 📊 Evaluación

| Componente | Peso |
|---|---|
| Autoevaluaciones (10) | 15% |
| Foros de discusión (2) | 20% |
| Actividad integradora (2 prácticas) | 40% |
| Examen Final | 25% |

*Pesos tomados de mi cronograma del trimestre; confirmar en el campus.*

---

## 🛠️ Stack utilizado

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat)
![NetworkX](https://img.shields.io/badge/NetworkX-4C78A8?style=flat)
