# UD07 · Análisis de datos — Presentación y Visualización de Datos (T4)

> **Fuente:** guía académica "Unidad 7 – Análisis de datos" (LMS UDaVinci, 18 pp.). Los documentos de Recursos y Bibliografía son los mismos de las unidades anteriores (son de la asignatura, no de la unidad) y no traen material específico de análisis de datos. El texto del PDF se extrajo con muchos párrafos mezclados o con errores de codificación; la idea se reconstruyó, pero lo que no se pudo confirmar está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en un solo bloque, con preguntas de comprensión y respuestas modelo (sección 11). Semana 7: **sin foro y sin actividad práctica**.
> **Código:** el script [`codigo/analisis_de_datos_ejemplos.py`](../codigo/analisis_de_datos_ejemplos.py) se **ejecutó**, generó la figura (con **datos inventados**, solo para ilustrar) y verificó las cifras de los ejemplos.
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.

---

## 1. Resumen ejecutivo

- Analizar datos es examinar un conjunto de datos para sacar conclusiones y decidir mejor. La guía lo organiza en cuatro fases: **recolección → sistematización → análisis → conclusiones**.
- Hay dos técnicas generales: **cuantitativa** (números) y **cualitativa** (texto y criterio del analista).
- Los cuatro tipos de análisis responden cuatro preguntas: **descriptivo** (¿qué pasó?), **diagnóstico** (¿por qué?), **predictivo** (¿qué pasará?) y **prescriptivo** (¿qué hago?).
- La unidad también cubre la importancia y el impacto del análisis, cuatro herramientas (Power BI, Google Analytics, Minitab, Oracle Analytics) y el "futuro" (aprendizaje automático sin código, R y Python).
- **Imprecisiones de la guía:** no trata la visualización, afirma sin fuente que el análisis cuantitativo es "previo al estudio científico" y que el cualitativo "no tiene alcance universal", y mezcla la película *Moneyball* con un método (sección 10).

## 2. Ruta de estudio

1. Qué es analizar datos y sus fases
2. Cuantitativo y cualitativo
3. Tablas de frecuencias (absoluta, relativa, acumulada)
4. Los cuatro tipos de análisis
5. Importancia, impacto y herramientas
6. Way of Work, imprecisiones y autoevaluación

## 📌 Aplicación profesional

- **Plataforma de domicilios:** el dashboard de pedidos es **descriptivo**; el árbol de descomposición por zona lo vuelve **diagnóstico**; el pronóstico del mes siguiente es **predictivo**; asignar repartidores con restricciones es **prescriptivo**.
- **Clínica veterinaria:** las reseñas de los clientes son un caso **cualitativo** (se codifican por tema); las citas por mes, uno **cuantitativo**.
- **Power BI:** casi todo lo que se construye allí es descriptivo; el salto a diagnóstico es diseñar jerarquías y comparaciones pensadas para el "¿por qué?".

---

## 3. Qué es analizar datos y sus fases

- **Definición de la guía:** una rama de la ciencia que mira un conjunto de datos para hacer inferencias, ya sea para decidir o para aprender. Integra la **recolección, el procesamiento y la interpretación** de los datos.
- **Fases:**

| Fase | Qué se hace | Herramientas que menciona la guía |
|---|---|---|
| Recolección | Cuestionarios, encuestas, entrevistas, sobre un problema ya delimitado | Planeación y un instrumento de medición estructurado |
| Sistematización | Organizar y representar: tablas de frecuencias y gráficos | Excel |
| Análisis | Integrar el recorrido (problema, datos, tablas, gráficos) y describir | Estadística descriptiva |
| Conclusiones | Estrategias de solución y previsión; debe haber correspondencia entre problema, objetivos y conclusiones | — |

- **Análisis exploratorio** *(complemento)*: el análisis exploratorio revisa los datos con "mente abierta", sin aplicar un modelo particular, y suele hacerse en el primer contacto con ellos. Es lo que haces en Power BI al arrastrar campos al lienzo antes de definir medidas. Su obra de referencia es Tukey (1977).

## 4. Dos técnicas: cuantitativa y cualitativa

| | Cuantitativa | Cualitativa |
|---|---|---|
| Datos | Numéricos (el proceso o fenómeno) | Texto escrito (entrevistas, documentos) |
| Pasos de la guía | Depurar y quitar atípicos → aplicar el modelo → elaborar resultados → interpretar | Capturar o transcribir → codificar → integrar |
| Modelos de la guía | Decisión, inventario, transporte, colas, simulación, Markov, programación lineal, regresión | Dos tradiciones: lingüística y sociológica |
| Ventaja / límite | Conclusiones medibles | Depende de la experiencia del analista |

- Sobre las dos tradiciones, que la guía menciona sin cita *(complemento)*: la tradición lingüística trata el texto como objeto de análisis en sí mismo y la sociológica lo trata como una ventana a la experiencia humana (Ryan y Bernard, 2000).
- La guía dice que el cuantitativo se hace "en la etapa previa al estudio científico": es una generalización sin fuente **[verificar]**.

## 5. Tablas de frecuencias

| Tipo | Qué cuenta | Cómo se calcula |
|---|---|---|
| **Absoluta** | Cuántas veces aparece cada categoría | Conteo |
| **Relativa** | Su peso en el total | Absoluta ÷ total |
| **Acumulada** | La suma progresiva | Suma de las anteriores |

Ejemplo con 100 pedidos en cuatro categorías de demora (datos inventados):

| Categoría | Absoluta | Relativa | Acumulada |
|---|---|---|---|
| A | 20 | 0,20 | 20 |
| B | 30 | 0,30 | 50 |
| C | 30 | 0,30 | 80 |
| D | 20 | 0,20 | 100 |

**Lectura:** A y B juntas son el **50 %** de los pedidos (la acumulada en B). Es la base de un histograma o un Pareto (ver UD4).

## 6. Los cuatro tipos de análisis

| Tipo | Pregunta | Ejemplo en una plataforma de domicilios | Cómo lo hace la guía |
|---|---|---|---|
| Descriptivo | ¿Qué pasó? | Pedidos por mes | Estadística descriptiva |
| Diagnóstico | ¿Por qué pasó? | ¿Qué zona explica el crecimiento? | "Atiende por qué sucede" |
| Predictivo | ¿Qué pasará? | Pedidos del mes próximo | Datos históricos confiables |
| Prescriptivo | ¿Qué hago? | Cómo asignar repartidores | Modelos y *software* especializado |

- La clasificación se asocia al modelo de madurez de Gartner *(complemento)*: el modelo plantea una progresión donde cada etapa aumenta en complejidad, sofisticación y valor estratégico. La atribución al artículo original de 2013 es de acceso cerrado y se cita de forma indirecta, así que **no lo cito como fuente primaria** **[verificar]**.
- La guía añade, sin desarrollarlos, los conceptos *Data driven*, *Small Data*, *Big Data* y *Business Intelligence*, además de programación lineal e investigación de operaciones.

![Cuatro preguntas, cuatro tipos de análisis](../img/analisis_cuatro_tipos.png)

*(Datos inventados; la figura la genera `codigo/analisis_de_datos_ejemplos.py`, que verifica todas las cifras.)*

| Tipo | Resultado verificado |
|---|---|
| Descriptivo | Total mensual de 100 (enero) a 146 mil (diciembre), **+46 %**; suma anual 1.435 mil, promedio 119,6 mil/mes |
| Diagnóstico | De los 46 mil de aumento, el centro aporta **29 mil (63 %)** y la periferia 17 mil |
| Predictivo | Tendencia de **+3,9 mil/mes** (R² = 0,97); mes 13 ≈ **145 mil** |
| Prescriptivo | Maximizar `5x + 4y` con `x + y ≤ 60`, `x ≤ 40`, `y ≤ 35` da `x = 40`, `y = 20`, valor **280** |

**Cuidado con el pronóstico:** es una extrapolación lineal de **12 puntos**, sin estacionalidad y sin intervalo. Un backtest sencillo (ajustar con 9 meses y predecir los 3 últimos) da 130, 134 y 137 mil frente a los reales 131, 138 y 146 mil; el error medio es **3,3 %**, pero la recta **subestima** el final porque el crecimiento se acelera. Un R² alto describe el pasado, no garantiza el futuro.

## 7. Importancia e impacto

- **Importancia (guía):** segmentación, mejor toma de decisiones, satisfacción del cliente, optimización de procesos, ahorro de costes y detección de oportunidades.
- **Impacto (guía):** objetivos estratégicos definidos, decisiones más adecuadas, mejora continua, eficiencia operativa, innovación, seguridad de los datos y gestión de clientes.
- Son listas de beneficios **sin evidencia ni fuentes**: sirven como marco, no como resultado demostrado.

## 8. Herramientas y futuro

| Herramienta | Qué dice la guía | Comentario |
|---|---|---|
| **Power BI** | Plataforma unificada de BI, con Teams y Excel, IA y visuales personalizados | La tenemos en el trabajo diario |
| **Google Analytics** | Un código de seguimiento recoge datos seudonimizados de la visita; fuente de tráfico, navegador, dispositivo | Analítica web |
| **Minitab** | Paquete estadístico de control de calidad | Ver abajo |
| **Oracle Analytics** | Ingesta, modelado, preparación, visualización; IA, aprendizaje automático y lenguaje natural | Texto de proveedor |
| **R y Python** (futuro) | Código abierto; modelos, series de tiempo, aprendizaje automático | Python con NumPy, pandas, Matplotlib, scikit-learn, TensorFlow y PyTorch |

- **Minitab (verificado):** fue desarrollado en Penn State por Barbara F. Ryan, Thomas A. Ryan Jr. y Brian L. Joiner en 1972. Según el departamento de Estadística de Penn State, Joiner llegó en 1971 con un paquete amigable llamado Omnitab; Thomas Ryan y Joiner, junto con Barbara Ryan, crearon Minitab.
- El "futuro" de la guía (aprendizaje automático sin código, visualización en cualquier lugar, lenguaje natural) es texto de producto, no una predicción fundamentada.

---

## 🗺️ Way of Work — Elegir el tipo de análisis y el gráfico que responde la pregunta

Checklist para no hacer un dashboard bonito que no decide nada.

| Paso | Qué hago | Con qué |
|---|---|---|
| 1. Pregunta | Escribo qué decisión se toma con el análisis | Una frase |
| 2. Tipo | ¿Qué pasó, por qué, qué pasará o qué hago? | Tabla de la sección 6 |
| 3. Datos | Reviso calidad, atípicos y faltantes antes de calcular | Depuración (UD2) |
| 4. Descriptivo | Tablas de frecuencias y medidas; gráfico según la pregunta | Viz UD3 a UD6 |
| 5. Diagnóstico | Desagrego por dimensiones hasta ver dónde se concentra | Árbol de descomposición, *drill-down* |
| 6. Predictivo / prescriptivo | Digo qué supuestos hay; hago un backtest y doy un rango, no un solo número | Modelo + escenarios |
| 7. Comunicar | Título con la conclusión, fuente y límites del análisis | Viz UD2 (contexto y narrativa) |

**Aviso:** si no puedes decir qué decisión cambia el resultado, todavía no tienes un análisis, tienes un reporte.

---

## 9. Equivalencias en BI y código *(complemento)*

| Tarea | Power BI | R | Python |
|---|---|---|---|
| Frecuencias absoluta, relativa y acumulada | Medidas DAX (`COUNTROWS`, `DIVIDE`, acumulado) | `count()`, `cumsum()` | `value_counts()`, `cumsum()` |
| Descriptivo | Tarjetas y tablas | `summary()`, `dplyr` | `describe()` |
| Diagnóstico | Árbol de descomposición, *drill-down* | `group_by()` + `summarise()` | `groupby()` |
| Predictivo | Pronóstico en líneas **[verificar versión]** | `lm()`, `forecast` | `numpy.polyfit`, `statsmodels` |
| Prescriptivo | (fuera de Power BI) | `lpSolve` **[verificar]** | `scipy.optimize.linprog` (ejecutado) |

## 10. Imprecisiones de la guía

- **No trata la visualización:** es una unidad de análisis en general y de herramientas. La conexión con los gráficos la hace quien estudia.
- **"El análisis cuantitativo se hace en la etapa previa al estudio científico":** no es preciso y no trae fuente **[verificar]**.
- **"El cualitativo no tiene alcance universal":** generalización sin fuente. Que no sea estadísticamente generalizable no lo hace menos riguroso.
- **Los cuatro tipos sin origen:** no cita el modelo de Gartner ni ninguna otra fuente.
- **Listas de beneficios sin evidencia** (importancia, impacto y "futuro").
- **Texto de proveedor en las herramientas:** Power BI, Oracle y Google Analytics se describen con lenguaje comercial, sin comparar ni dar límites.
- **Moneyball mezcla película y método.** Es una película de 2011 basada en el libro de Lewis (2003); sirve como ejemplo, no como prueba de que el análisis de datos "funciona en cualquier campo".
- **"Análisis de datos en Excel":** el texto se atribuye a la página de soporte de Microsoft, sin enlace **[verificar]**.
- **Errores de codificación en el PDF** ("an√°lisis") y párrafos mezclados: es un problema del archivo.
- **"Recuerda":** trae la descripción de la película con el texto revuelto.

## 11. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

1. *En la tabla de frecuencias de la sección 5, ¿qué porcentaje está en A y B juntas y qué tipo de frecuencia usaste?* **50 %**, con la **frecuencia acumulada** (20 + 30 = 50 de 100). En términos relativos: 0,20 + 0,30 = 0,50.
2. *Tu dashboard de pedidos muestra una caída del 12 % la semana pasada. ¿Qué tipo de análisis es mostrarla, cuál es el siguiente paso y qué dos recursos de Power BI usarías?* Es **descriptivo**; el siguiente paso es el **diagnóstico**: desagregar por zona, día, hora, canal o cliente hasta ver dónde se concentra, descartando antes un problema de datos. Recursos: **árbol de descomposición** y **segmentadores/*drill-down*** por jerarquía; también la función de explicar la disminución en un gráfico **[verificar nombre exacto]**.
3. *Un compañero propone presentar como cifra segura el pronóstico del mes 13 con la recta del ejemplo. ¿Qué dos riesgos le señalas y qué análisis pides?* (a) **Extrapolación sin estacionalidad:** 12 puntos son un solo ciclo anual y el ritmo puede cambiar (el backtest subestimó el final, 137 frente a 146 mil). (b) **Cifra sin incertidumbre:** un R² de 0,97 describe el pasado, no garantiza el futuro. Pido una **descomposición** de la serie, un **backtest** y un **intervalo o escenarios** (bajo, base, alto).

## 12. Actividad de la semana

Esta semana **no hay foro ni actividad práctica**. El cierre de la guía trae una autoevaluación "Relaciona" sin calificación, de cuatro pares: **el análisis de datos** (proceso en el que el analista somete datos cuantitativos o cualitativos a análisis e interpretación), **las dos técnicas** (análisis cuantitativo y cualitativo), **conclusiones** (estrategias de solución, previsión y prospectiva) y **análisis predictivos** (predicciones sobre el futuro a partir de datos históricos confiables). El apartado "Recuerda" trae la película *Moneyball* (2011).

## 13. Conexiones con lo ya estudiado

- **Viz UD1 y UD2:** el análisis empieza con una decisión y una pregunta; el contexto y el mensaje se definen antes de graficar.
- **Viz UD3 y UD4:** dispersión, histograma y bala son herramientas del análisis descriptivo y exploratorio.
- **Viz UD5 y UD6:** el árbol de probabilidad, el treemap y la red muestran composición y relaciones para el diagnóstico.
- **R, UD3 (T4):** el análisis de redes y comunidades como técnica cuantitativa.
- **Estadística (T2):** series de tiempo, regresión y análisis de decisiones son los modelos cuantitativos que la guía enumera.
- **Minería de datos (T3):** el análisis cualitativo de texto se conecta con el PLN.

## 🧠 Lo que debes recordar

- Analizar = **recolectar, sistematizar, analizar, concluir**.
- **Cuantitativo** (números) y **cualitativo** (texto y criterio del analista).
- Frecuencia **absoluta, relativa y acumulada**: tres cosas distintas.
- **Descriptivo** (qué pasó), **diagnóstico** (por qué), **predictivo** (qué pasará), **prescriptivo** (qué hago).
- Un dashboard casi siempre es descriptivo; para diagnosticar hay que diseñarlo para el "¿por qué?".
- Un pronóstico lleva supuestos, backtest y un rango.
- Las herramientas cambian; el proceso y el criterio, no.

## Referencias (APA 7)

Hoaglin, D. C. (2003). John W. Tukey and data analysis. *Statistical Science, 18*(3), 311–318.

Lewis, M. (2003). *Moneyball: The art of winning an unfair game*. W. W. Norton & Company.

Miller, B. (Director). (2011). *Moneyball* [Película]. Columbia Pictures.

Ryan, G. W., & Bernard, H. R. (2000). Data management and analysis methods. En N. K. Denzin & Y. S. Lincoln (Eds.), *Handbook of qualitative research* (2.ª ed., pp. 769–802). Sage Publications.

Tukey, J. W. (1977). *Exploratory data analysis*. Addison-Wesley.

Universidad DaVinci. (s. f.). *Análisis de datos* [Material de la Unidad 7]. Presentación y Visualización de Datos. LMS Universidad DaVinci.

Universidad Estatal de Pensilvania, Departamento de Estadística. (s. f.). *Department of Statistics history*. https://science.psu.edu/stat/our-department/history

> Pendiente de confirmar: la clasificación de cuatro tipos de analítica (Gartner) **no tiene referencia formal** hasta verificar el original; el nombre y la ubicación de las funciones de Power BI mencionadas; el texto de Microsoft sobre "Análisis de datos en Excel"; y la ficha del filme en el formato de tu docente.
