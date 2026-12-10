# UD02 · Pre-procesamiento y procesamiento de datos — Descubrimiento de Conocimiento con Lenguaje R (T4)

> **Fuente:** guía académica "Unidad 2 – Pre-procesamiento y procesamiento de datos" (LMS UDaVinci). Los documentos de Recursos y Bibliografía son los mismos de la Unidad 1 (son del curso, no de la unidad). El texto del PDF se extrajo con partes mezcladas; lo que no se leyó con claridad está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en 4 bloques, con preguntas de comprensión (resumen en la sección 11). Semana 2: sin foro ni actividad práctica.
> **Sobre el código:** R **no está disponible en mi entorno de trabajo**, así que el código R **no se ejecutó**: córrelo en RStudio. Las cifras de los ejemplos (mini-ETL, intervalos, pruebas, chi² y regresión) se verificaron replicando el cálculo en Python (numpy/scipy).
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo verificado en fuentes reales.
> **Orden:** la guía va ETL → inferencia → regresión → pruebas de hipótesis. Aquí lo reordené (ETL → inferencia → pruebas → regresión) porque `t.test()` y los p-valores de `lm()` necesitan primero los conceptos de hipótesis.

---

## 1. Resumen ejecutivo

- **Pre-procesamiento** = obtener y limpiar los datos; **procesamiento** = analizarlos (inferencia, pruebas, regresión).
- **ETL** (*Extract-Transform-Load*): extraer, limpiar, transformar, cargar (y actualizar). La limpieza se resume en cinco verbos: **depurar, corregir, estandarizar, relacionar, consolidar**. Se estandariza **antes** de deduplicar y los registros rechazados se **guardan** aparte.
- **Inferencia:** a partir de una muestra se estima un parámetro con un valor (**puntual**) o con un rango (**intervalo de confianza**). Confianza = 1 − α. Más confianza → intervalo más ancho; más n → más angosto.
- **Pruebas de hipótesis:** H0 (no pasa nada) vs H1. Si **p < α** se rechaza H0; si **p ≥ α** *no* se rechaza (no es "aceptar"). Error tipo I (α, falsa alarma) y tipo II (β, efecto perdido); potencia = 1 − β.
- **En R:** `shapiro.test` (normalidad), `var.test` (varianzas), `t.test` (medias), `chisq.test` (categóricas). Declara siempre `var.equal`.
- **Regresión:** todo con `lm(y ~ x)`; los modelos no lineales cambian la fórmula (`log()`, `I(x^2)`). `summary()` entrega coeficientes, p-valores, R² y F; `predict()` estima. No extrapolar.
- **p-valor ≠ P(H0 cierta) ≠ tamaño del efecto** (Wasserstein y Lazar, 2016).

## 2. Ruta de estudio

1. ETL y limpieza de datos (tema 2.1)
2. Inferencia estadística: estimación e intervalos de confianza (tema 2.2)
3. Pruebas de hipótesis y su versión en R (tema 2.4)
4. Modelos de regresión (tema 2.3)
5. Way of Work, imprecisiones de la guía y autoevaluación

## 📌 Aplicación profesional

Esta unidad es la "caja de herramientas" que va entre el dato crudo y la conclusión:

- **Plataforma de domicilios:** limpias los pedidos (duplicados, nombres sucios, vacíos), calculas el intervalo del tiempo medio de entrega, pruebas si una versión nueva de la app reduce ese tiempo y modelas cómo cambia el costo con el volumen de ventas.
- **Clínica veterinaria:** estandarizas los nombres de pacientes antes de contar citas únicas, comparas el valor medio de la consulta entre dos sedes y revisas con `chisq.test` si el tipo de mascota se asocia con el tipo de servicio.

Para tu perfil de BI: la "T" de ETL es lo que haces en Power Query o SQL; el intervalo y la prueba son el respaldo estadístico de una comparación que ya muestras en un visual; y `lm` es la línea de tendencia de un diagrama de dispersión, pero con los números a la vista.

---

## 3. ETL y limpieza de datos (tema 2.1)

### 3.1 Pre-procesamiento vs procesamiento

🟢 **En palabras simples:** antes de analizar hay que **conseguir y limpiar** los datos (pre-procesamiento). Después se **analizan** (procesamiento). Según la guía, el pre-procesamiento expone el contenido de información de los datos en bruto y el procesamiento produce información significativa.

### 3.2 Las etapas del ETL

🔵 **Definición técnica:** **ETL** toma datos de varios orígenes (CRM, ERP, redes sociales) y alimenta un *datawarehouse* o *datamart* con datos de calidad. La guía lo desglosa en cinco etapas:

| Etapa | Qué se hace |
|---|---|
| **Extracción** | traer los datos de cada fuente; hacerlo **fuera de horas pico** para no saturar el sistema de origen |
| **Limpieza** | comprobar calidad, eliminar duplicados, corregir errores, completar vacíos; los registros rechazados se **guardan en tablas aparte** como respaldo |
| **Transformación** | seleccionar columnas, traducir códigos (M/F → 1/2), codificar valores libres ("Señor" → "Sr"), valores derivados, uniones, totales, claves, pivotar, dividir columnas |
| **Carga** | llevar el resultado a las tablas finales, respetando las restricciones de la base de destino |
| **Actualización** | refrescar el almacén cuando llegan datos nuevos |

- **Limpieza en cinco verbos:** depurar, corregir, estandarizar, relacionar y consolidar.
- **Herramientas ETL:** ahorran desarrollo a medida y aprovechan paralelismo de **datos**, de **segmentación** (*pipeline*) y de **componentes**. La guía añade las capacidades que evalúa Gartner: conectividad, transformación, metadatos, entorno de diseño, gestión de datos, operación y arquitectura.
- **Debate de etapas:** algunos autores separan la limpieza como etapa propia y otros la incluyen dentro de la transformación; la guía usa cinco etapas.

### 3.3 Ejemplo en R: mini-ETL (plataforma de domicilios)

```r
pedidos <- data.frame(
  id      = c(1, 2, 2, 3, 4),
  cliente = c("Ana", "Luis", "luis ", "ana ", NA),
  sexo    = c("F", "M", "M", "F", "M"),
  valor   = c(25000, 18000, 18000, NA, 32000)
)

pedidos$cliente <- tolower(trimws(pedidos$cliente))   # estandarizar
pedidos <- pedidos[!duplicated(pedidos), ]            # deduplicar (5 -> 4 filas)
rechazados <- pedidos[is.na(pedidos$cliente), ]       # respaldo (id 4)
limpio     <- pedidos[!is.na(pedidos$cliente), ]      # ids 1, 2, 3

limpio$sexo_cod <- ifelse(limpio$sexo == "M", 1, 2)   # traducir códigos
limpio$iva      <- limpio$valor * 0.19                # valor derivado
aggregate(valor ~ sexo_cod, data = limpio, FUN = sum) # 1 -> 18000, 2 -> 25000
write.csv(limpio, "pedidos_limpio.csv", row.names = FALSE)   # carga
```

**Verificado (réplica en Python):** el deduplicado pasa de 5 a 4 filas; **sin** estandarizar antes, `duplicated()` detecta 0 duplicados porque `"Luis"` y `"luis "` parecen filas distintas. El registro rechazado es el id 4 (valor 32.000, que no entra al resumen).

### 3.4 En un proyecto real

- La "T" es lo que haces en **Power Query** o en **SQL**. En Snowflake lo habitual hoy es cargar primero y transformar después (**ELT**): la misma idea con el orden cambiado *(complemento)*.
- Conecta con la Unidad 1: cuando el volumen no cabe en RAM, el mapper/reducer de Hadoop es esa misma transformación a gran escala.

### 3.5 Errores comunes

- **Estandarizar antes de deduplicar** (si no, los duplicados "sucios" sobreviven).
- **Borrar en vez de respaldar:** rechazar o imputar es una decisión de negocio; conserva lo rechazado por si hay que volver atrás.
- **Extraer en horas pico:** puede ralentizar o colapsar el sistema de origen.

---

## 4. Inferencia estadística: estimación e intervalos (tema 2.2)

🟢 **En palabras simples:** casi nunca tienes a toda la población; tienes una **muestra**. La inferencia usa la muestra para decir algo sobre la población, con un número (estimación **puntual**) o con un rango y una confianza (estimación por **intervalo**).

🔵 **Definición técnica:**

- **Parámetro** (de la población, desconocido, μ) vs **estadístico** (de la muestra, x̄), que es su **estimador**.
- **Error estándar:** SE = s/√n. Si n sube, el SE baja.
- **Intervalo de confianza** para la media: x̄ ± t(1−α/2, n−1) · SE.
- **Nivel de confianza** = 1 − α (con α = 0,05, el 95 %).
- Más confianza → intervalo más **ancho**; más n → más **angosto**.

**Ejemplo en R** (grupo *med* de la guía, n = 10):

```r
med <- c(15, 10, 13, 7, 9, 8, 21, 9, 14, 8)

mean(med)                       # 11.4  (estimación puntual)
sd(med)                         # 4.3512
sd(med) / sqrt(length(med))     # 1.376 (error estándar)

t.test(med, conf.level = 0.95)$conf.int   # 8.2873 14.5127
t.test(med, conf.level = 0.90)$conf.int   # 8.8777 13.9223
t.test(med, conf.level = 0.99)$conf.int   # 6.9283 15.8717
```

| Confianza | Intervalo | Ancho |
|---|---|---|
| 90 % | (8,8777; 13,9223) | 5,0 |
| 95 % | (8,2873; 14,5127) | 6,2 |
| 99 % | (6,9283; 15,8717) | 8,9 |

**Precisión sobre la guía:** habla de la confianza como "bondad de ajuste". No es esa idea: la bondad de ajuste mide qué tan bien una distribución o un modelo se ajusta a los datos (como en chi²). La confianza describe el **procedimiento** de construir el intervalo.

**En un proyecto real:** un dashboard que muestra "conversión = 3,2 %" sin intervalo es una estimación puntual sin contexto. En Power BI, la banda de confianza de una línea de tendencia hace esto mismo. En Snowflake, `SAMPLE` te da una muestra para explorar y, cuanto menor es, más ancho es el intervalo.

**Errores comunes:**

- **"Hay 95 % de probabilidad de que μ esté en este intervalo."** μ es fija. Lo correcto: si repitieras el muestreo muchas veces, el 95 % de los intervalos construidos así contendría a μ.
- **Confundir confianza con significación** (son complementarias: α = 1 − confianza).
- **Usar la normal con muestras pequeñas:** `t.test` usa la t de Student (colas más pesadas, intervalo más ancho).
- **Creer que un n grande arregla un muestreo sesgado:** reduce el error aleatorio, no el sesgo.

---

## 5. Pruebas de hipótesis (tema 2.4)

🟢 **En palabras simples:** es un juicio. Asumes que **no pasa nada** (H0) y preguntas: ¿qué tan raros serían mis datos si eso fuera cierto? Si son demasiado raros, rechazas H0.

🔵 **Definición técnica:**

- **H0:** no hay efecto o diferencia. **H1:** sí lo hay. Puede ser **bilateral** (≠) o **unilateral** (< o >), y se define *antes* de ver los datos.
- **Estadístico de contraste:** número que resume qué tan lejos están los datos de H0 (por ejemplo, t). La **región de rechazo** es el conjunto de valores donde se rechaza H0.
- **p-valor:** probabilidad de observar un resultado tan extremo o más, **si H0 fuera cierta**.
- **Regla:** p < α → se rechaza H0; p ≥ α → **no** se rechaza.

| | H0 cierta | H0 falsa |
|---|---|---|
| Rechazas H0 | **Error tipo I** (α): falsa alarma | Acierto (potencia = 1 − β) |
| No rechazas H0 | Acierto | **Error tipo II** (β): se te escapó el efecto |

**Qué prueba usar (según la guía):**

| Pregunta | Función en R |
|---|---|
| ¿Es normal? | `shapiro.test`, `ks.test` |
| ¿Varianzas iguales? | `var.test` (si hay normalidad); `fligner.test`, `bartlett.test`, `leveneTest` |
| ¿Dos medias distintas? | `t.test` (argumentos: `x`, `y`, `alternative`, `mu`, `paired`, `var.equal`, `conf.level`) |
| ¿Dos categóricas asociadas? | `chisq.test` |

### 5.1 Ejemplo en R: *med* vs *placebo* (n = 10 cada uno)

```r
med     <- c(15, 10, 13, 7, 9, 8, 21, 9, 14, 8)
placebo <- c(15, 14, 12, 8, 14, 7, 16, 10, 15, 12)

shapiro.test(med)       # W = 0.8666, p = 0.0913
shapiro.test(placebo)   # W = 0.9125, p = 0.2986
var.test(med, placebo)  # F = 1.979, p = 0.3237

t.test(med, placebo, alternative = "less", var.equal = TRUE)
# t = -0.5331, df = 18, p-value = 0.3002
# IC: (-Inf, 2.0274);  medias: 11.4 y 12.3
```

**Lectura:** los p de normalidad y de varianzas son > 0,05, así que no hay evidencia contra esos supuestos. En el t-test, p = 0,30 > 0,05: **no se rechaza H0**; los datos no muestran evidencia de que *med* baje el valor frente al placebo.

### 5.2 Chi-cuadrado (independencia entre categóricas)

```r
tabla <- matrix(c(1, 40, 25,
                  10, 80, 12,
                  30, 60, 0), ncol = 3)
chisq.test(tabla)   # X-squared = 69.083, df = 4, p-value ≈ 3.5e-14
```

p ≈ 0 → se rechaza la independencia: las variables están asociadas. Los esperados mínimos son 9,47 (≥ 5), así que la prueba es válida.

### 5.3 En un proyecto real

Test A/B de dos versiones de la app de domicilios: H0 = "el tiempo medio de entrega es igual"; `t.test` sobre los tiempos de cada grupo. `chisq.test` sirve para ver si el tipo de cliente se asocia con el canal de pedido. Tu rol real es dudar de un "esta versión mejoró 5 %" cuando p = 0,30.

### 5.4 Errores comunes e imprecisiones de la guía

- **"No rechazar H0" ≠ "las medias son iguales".** Con n = 10 la potencia es baja: puede haber efecto y no verse.
- **Ejemplo de la altura (1,70):** la guía dice que con p > 0,05 "rechazamos H0". Está al revés: p > 0,05 → **no** se rechaza.
- **Shapiro-Wilk "máximo 50":** la guía lo dice así, pero la documentación de R indica que `shapiro.test` acepta entre 3 y 5000 observaciones.
- **`var.equal`:** su valor por defecto es `FALSE` (Welch), pero la salida de la guía (df = 18, p = 0,3002) corresponde a `TRUE`. Con el defecto saldría df ≈ 16,25 y p ≈ 0,3006. La conclusión no cambia, pero hay que declarar el argumento.
- **p-valor no es la probabilidad de que H0 sea cierta**, ni mide el tamaño del efecto (Wasserstein y Lazar, 2016).

---

## 6. Modelos de regresión (tema 2.3)

🟢 **En palabras simples:** buscas una **fórmula** que explique una variable (respuesta) a partir de otras (explicativas), para describir la relación y predecir.

🔵 **Definición técnica:**

| Modelo | Forma | En R |
|---|---|---|
| Simple | y = a + b·x | `lm(y ~ x)` |
| Múltiple | y = a + b₁x₁ + b₂x₂ + … | `lm(y ~ x1 + x2)` |
| Logarítmica | y = a + b·ln(x) | `lm(y ~ log(x))` |
| Exponencial | ln(y) = a + b·x | `lm(log(y) ~ x)` |
| Cuadrática | y = a + b·x + c·x² | `lm(y ~ x + I(x^2))` |

Todos se ajustan con `lm()`; solo cambia la fórmula. `summary(modelo)` resume el ajuste y `predict(modelo, newdata = data.frame(x = ...))` estima. En el modelo exponencial la respuesta queda en escala logarítmica: para predecir hay que aplicar `exp()`.

### 6.1 Ejemplo en R (datos de la guía, n = 6)

```r
ventas <- c(100, 150, 200, 220, 300, 320)
gastos <- c(16, 32, 48, 56, 64, 80)

m <- lm(gastos ~ ventas)
summary(m)
predict(m, data.frame(ventas = 250))   # 58.56
```

| Resultado | Valor |
|---|---|
| Intercepto | −7,3621 |
| Pendiente | 0,2637 |
| R² / R² ajustado | 0,9566 / 0,9457 |
| p de la pendiente | 0,0007 |
| Error residual | 5,326 (4 g.l.) |
| F | 88,13 (p = 0,0007) |

Interpretación: por cada unidad más de ventas, los gastos suben 0,26 en promedio; el modelo explica el 95,7 % de la variación y la pendiente es significativa.

### 6.2 Cómo leer `summary(lm(...))`

Salida reconstruida con los números verificados en Python (el formato exacto en RStudio puede variar un poco):

```
Call:
lm(formula = gastos ~ ventas)

Residuals:
      1       2       3       4       5       6
-3.0079 -0.1929  2.6222  5.3482 -7.7478  2.9782

Coefficients:
            Estimate Std. Error t value Pr(>|t|)
(Intercept) -7.36208    6.41873  -1.147 0.315337
ventas       0.26370    0.02809   9.388 0.000717 ***

Residual standard error: 5.326 on 4 degrees of freedom
Multiple R-squared:  0.9566,  Adjusted R-squared:  0.9457
F-statistic: 88.13 on 1 and 4 DF,  p-value: 0.0007173
```

| Parte | Qué significa |
|---|---|
| **Call** | La fórmula ajustada; confirma cuál es la respuesta (izquierda de `~`). |
| **Residuals** | Real − predicho. Con muchos datos R muestra cinco números resumen; con pocos grados de libertad imprime todos. Buscar: centrados en 0, sin patrón. Aquí el obs. 5 (−7,75) es el peor ajustado. |
| **Estimate** | El coeficiente estimado. |
| **Std. Error** | Incertidumbre del coeficiente (como el SE del apartado 4). |
| **t value** | Estimate / Std. Error: cuántos errores estándar está de 0. |
| **Pr(>\|t\|)** | p-valor de H0: "el coeficiente es 0". Los asteriscos son un atajo visual (`***` p < 0,001; `**` < 0,01; `*` < 0,05; `.` < 0,1). |
| **Residual standard error** | Desviación típica de los residuos, en las unidades de la respuesta (n − 2 g.l.). |
| **R² y R² ajustado** | Proporción de variación explicada; el ajustado penaliza el número de variables y es el que se usa para comparar modelos con distinto número de explicativas. |
| **F-statistic** | Prueba global (H0: ninguna variable sirve). Con una sola variable F = t² (9,388² ≈ 88,13); cobra sentido en la regresión múltiple. |

**Orden de lectura sugerido:** (1) ¿el modelo en conjunto sirve? (F) → (2) ¿qué variables importan? (p de cada coeficiente) → (3) ¿cuánto explica? (R² ajustado) → (4) ¿cuánto me equivoco? (error residual) → (5) ¿los residuos se ven razonables?

### 6.3 En un proyecto real

Es la línea de tendencia de un diagrama de dispersión en Power BI, pero con los números a la vista. Sirve para pronosticar demanda o costos; la regresión múltiple es la base de modelar con varias variables y el primer modelo supervisado hacia Machine Learning.

### 6.4 Errores comunes e imprecisiones de la guía

- **La dirección importa:** la guía ajusta `gastos ~ ventas`. `ventas ~ gastos` da otra recta (intercepto 36,04; pendiente 3,63) con el mismo R². Decide cuál es causa y cuál efecto *antes* de ajustar.
- **"R² cercano a 1 → casi sin error" es un exceso**, sobre todo con n = 6: los residuos van de −7,7 a +5,3.
- **Extrapolar:** predecir con ventas = 1000 daría 256,3, muy fuera del rango observado (100–320).
- **Elegir el modelo solo por R²:** con estos datos, `lm(gastos ~ log(ventas))` da R² = 0,963 y el lineal 0,957; con 6 puntos la diferencia no es concluyente. Mira residuos y sentido del negocio. (El cuadrático ajusta con coeficientes −0,000417, 0,4427 y −24,07; el exponencial, con `log(gastos)`, da R² = 0,883 en escala log.)
- **Correlación ≠ causalidad.**

---

## 🗺️ Way of Work — Limpiar y comparar dos grupos en R

Checklist para pasar de un archivo sucio a una conclusión defendible (ejemplo: tiempo de entrega de dos versiones de una app de domicilios).

| Paso | Qué hago | Función en R |
|---|---|---|
| 1. Pregunta | ¿Qué comparo y con qué decisión? Defino H0, H1 y α **antes** de mirar | — |
| 2. Importar y revisar | Cargar el archivo y revisar tipos, vacíos y duplicados | `read.csv`, `str`, `summary`, `colSums(is.na(.))` |
| 3. Limpiar | Estandarizar texto, deduplicar, tratar vacíos; guardar rechazados | `tolower`, `trimws`, `duplicated`, `ifelse` |
| 4. Describir y graficar | Media, sd, boxplot por grupo; buscar atípicos | `tapply`, `boxplot` |
| 5. Verificar supuestos | Normalidad y varianzas por grupo | `shapiro.test`, `var.test` |
| 6. Contrastar | Elegir prueba, declarar `var.equal`, ejecutar | `t.test(..., var.equal = , alternative = )` |
| 7. Interpretar | Decisión (rechazar / no rechazar), IC, tamaño del efecto y límites (n, potencia) | `$conf.int`, diferencia de medias |

**Aviso:** con p ≥ α no concluyas "son iguales": di "no hay evidencia suficiente" y revisa el n.

---

## 7. Equivalencias R · SQL · DAX *(complemento)*

| Tarea | R | SQL (Snowflake) | DAX / Power BI |
|---|---|---|---|
| Quitar espacios y pasar a minúscula | `tolower(trimws(x))` | `LOWER(TRIM(x))` | Power Query: *Recortar* + *Minúsculas* |
| Eliminar duplicados | `df[!duplicated(df), ]` | `SELECT DISTINCT` / `QUALIFY ROW_NUMBER() = 1` | Power Query: *Quitar duplicados* |
| Condicional | `ifelse(c, a, b)` | `IFF(c, a, b)` / `CASE` | `IF` / `SWITCH` |
| Agrupar y sumar | `aggregate(valor ~ g, df, sum)` | `GROUP BY g` | `SUMMARIZE` / medida con `SUM` |
| Muestra aleatoria | `df[sample(nrow(df), n), ]` | `SAMPLE (n ROWS)` | — |
| Media, desviación | `mean`, `sd` | `AVG`, `STDDEV` | `AVERAGE`, `STDEV.S` |
| Tendencia | `lm(y ~ x)` | `REGR_SLOPE`, `REGR_INTERCEPT` | línea de tendencia (panel Analytics) |

## 8. Conexiones con lo ya estudiado

- **ADME (T2):** inferencia, pruebas de hipótesis, chi² y regresión ya se vieron en Python; aquí se traducen a R y se afinan las lecturas (p-valor, potencia, `var.equal`).
- **UD1 de R:** `lm`, `cor` y `predict` ya aparecieron; ahora se leen con `summary`. La transformación a escala de Hadoop retoma la "T" de ETL.
- **Viz (T4):** un intervalo de confianza dibujado como banda o barra de error es una de las formas más honestas de comunicar incertidumbre.

---

## 9. Código de apoyo

Los fragmentos de este notebook son autocontenidos: cópialos en un script `.R` y ejecútalos en RStudio. Para comprobar tus cifras, deberían coincidir con las de las tablas anteriores (mini-ETL: 5 → 4 filas y sumas 18.000 / 25.000; IC 95 % de *med*: 8,2873–14,5127; t = −0,5331; χ² = 69,083; pendiente 0,2637).

---

## 10. Fuentes complementarias

- **Para ETL y calidad de datos:** Pyle (1999) y Kimball y Caserta (2004).
- **Para interpretar p-valores:** Wasserstein y Lazar (2016): léelo antes de redactar cualquier conclusión estadística.
- **Para R en la práctica:** Wickham et al. (2023) (*R for Data Science*, libre en línea) cubre importación, limpieza y modelado con un enfoque moderno.
- **Documentación de R:** `?shapiro.test`, `?t.test`, `?chisq.test`, `?lm` y `?summary.lm`. Son la referencia exacta de argumentos y supuestos.

---

## 11. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

**Bloque 1 · ETL**

1. *¿Diferencia entre pre-procesamiento y procesamiento?* Pre-procesamiento = obtener y limpiar; procesamiento = analizar. En BI: limpiar y modelar la tabla en Power Query vs calcular la medida y el visual.
2. *¿Por qué estandarizar antes de `duplicated()`?* Porque `"Luis"` y `"luis "` parecen filas distintas; sin estandarizar no se detecta ningún duplicado.
3. *¿Por qué guardar los rechazados y extraer fuera de horas pico?* Para poder auditar o recuperar un registro (la decisión de rechazar o imputar es de negocio) y para no saturar el sistema de origen.

**Bloque 2 · Inferencia**

4. *¿Por qué el IC al 99 % es más ancho que al 90 %?* Para capturar μ en más casos hay que ampliar el rango. Para angostarlo sin bajar la confianza, aumenta n.
5. *"Hay 95 % de probabilidad de que μ esté en (8,29; 14,51)".* Incorrecto: el 95 % describe el procedimiento; μ es fija y el intervalo la contiene o no.
6. *¿Por qué mostrar el intervalo?* Una media sola esconde la incertidumbre; con pocos datos, "3,2 %" puede ser entre 1 % y 6 %, y eso cambia la decisión.

**Bloque 3 · Pruebas de hipótesis**

7. *Con p = 0,30, ¿qué concluyes?* No se rechaza H0: no hay evidencia de que *med* baje el valor. No puedes decir que sean iguales (potencia baja con n = 10). Más potencia: más n.
8. *"p = 0,04, hay 96 % de probabilidad de que mi versión sea mejor".* Invierte la condición: el p-valor es P(datos | H0), no P(hipótesis | datos).
9. *Error tipo I vs II en un A/B.* Tipo I: lanzar una versión que no mejora nada. Tipo II: descartar una que sí mejoraba. Cuál cuesta más depende del negocio.

**Bloque 4 · Regresión**

10. *Pendiente 0,2637 y R² 0,9566.* Por cada unidad más de ventas, los gastos suben 0,26 en promedio; el modelo explica el 95,7 % de la variación en esos datos (no implica causalidad ni buena predicción fuera de ellos).
11. *¿Por qué no predecir con ventas = 1000?* Está muy fuera del rango observado (100–320); no sabemos si la relación sigue siendo lineal.
12. *Cuadrático y exponencial.* `lm(gastos ~ ventas + I(ventas^2))` y `lm(log(gastos) ~ ventas)` (con `exp()` para predecir). Siempre `lm`; cambia la fórmula.

## 🧠 Lo que debes recordar

- Pre-procesar (ETL, limpiar) antes de procesar. Estandarizar antes de deduplicar; guardar lo rechazado.
- IC = x̄ ± t · (s/√n); más confianza, más ancho; el 95 % describe el procedimiento.
- H0 = nada pasa; p < α rechaza, p ≥ α no rechaza; tipo I = falsa alarma, tipo II = efecto perdido.
- Orden: normalidad → varianzas → `t.test`; `chisq.test` para categóricas; declara `var.equal`.
- `lm` + `summary` + `predict`; leer F → p de cada coeficiente → R² ajustado → error residual → residuos; no extrapolar.
- p-valor ≠ P(H0 cierta) ≠ tamaño del efecto.

## Referencias (APA 7)

Cayuela, L., y de la Cruz, M. (2022). *Análisis de datos ecológicos en R*. Ediciones Mundi-Prensa. *(Bibliografía oficial de la asignatura.)*

Kimball, R., y Caserta, J. (2004). *The data warehouse ETL toolkit: Practical techniques for extracting, cleaning, conforming, and delivering data*. Wiley.

Pyle, D. (1999). *Data preparation for data mining*. Morgan Kaufmann.

Wasserstein, R. L., y Lazar, N. A. (2016). The ASA's statement on p-values: Context, process, and purpose. *The American Statistician, 70*(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108

Wickham, H., Çetinkaya-Rundel, M., y Grolemund, G. (2023). *R for data science* (2.ª ed.). O'Reilly Media. https://r4ds.hadley.nz

> La guía cita a Pyle, pero **no verifiqué** que la cita textual que aparece en ella provenga de ese libro. El dato sobre `shapiro.test` (3 ≤ n ≤ 5000) viene de la documentación de R (`?shapiro.test`); los títulos y años de la bibliografía de artículos de la asignatura no se leyeron con claridad en el PDF **[verificar]**.
