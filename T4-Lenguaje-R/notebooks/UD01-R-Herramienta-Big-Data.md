# UD01 · R como herramienta para big data — Descubrimiento de Conocimiento con Lenguaje R (T4)

> **Fuente:** guía académica "Unidad 1 – R como herramienta para big data" (LMS UDaVinci) y su bibliografía. El texto del PDF se extrajo con partes mezcladas; lo que no se leyó con claridad está marcado **[verificar]**.
> **Estado:** Fase 1 (Deep Dive) completada en chat en 4 bloques, con preguntas de comprensión corregidas (resumen en la sección 14). Semana 1: sin foro ni actividad práctica.
> **Sobre el código:** R **no está disponible en mi entorno de trabajo**, así que el código R **no se ejecutó**: córrelo en RStudio. Las cifras de los ejemplos numéricos sí se verificaron replicando el cálculo en Python (numpy) y la lógica del conteo de palabras (mapper → ordenar → reducer) también se simuló en Python.
> **Complementos:** todo lo marcado *(complemento)* no está en la guía oficial; es apoyo para entender mejor.

---

## 1. Resumen ejecutivo

- **R** es un lenguaje y entorno libre (proyecto GNU, dialecto del lenguaje S) para cálculo estadístico y gráficos. Todo lo que creas es un **objeto** con nombre, contenido y atributos (`mode()`, `length()`).
- Se trabaja con **scripts `.R`** en un entorno como **RStudio** (o R Commander). Los paquetes se **instalan una vez** (`install.packages()`) y se **cargan en cada sesión** (`library()`).
- **Estructuras de datos:** vector, factor, matriz, lista y `data.frame`. Vector y matriz admiten un solo tipo; lista y `data.frame` mezclan tipos (en el `data.frame`, un tipo por columna). Si mezclas tipos en un vector, R convierte todo al más general **sin avisar**.
- **Factor** = enteros + diccionario de categorías (`levels`). Valida valores y sirve para agrupar, pero un valor fuera de los niveles genera `NA` con un *warning*, no un error.
- **Entrada/salida:** `read.table`/`read.csv`/`read.csv2` leen a `data.frame`; `write.table`/`write.csv` guardan. El problema típico es separador/decimal (Excel en español usa `;` y `,`).
- **Programación:** funciones propias con `function()`, `if/else`, `ifelse()` (vectorizado), `for`/`while`, y la familia `apply` (`sapply`, `tapply`…), preferible a los bucles.
- **Descriptiva:** `mean`, `median`, `var`, `sd` (muestrales, n−1), `quantile`, `fivenum`, `summary`, `table`; relación con `cov`/`cor`. La **moda no tiene función base** (`mode()` devuelve el tipo del objeto).
- **Predictiva:** `lm(y ~ x)` ajusta la recta por mínimos cuadrados; `predict()` estima; R² es la proporción de variabilidad explicada. No extrapolar; correlación ≠ causalidad.
- **Big data:** R carga todo en RAM, así que con volúmenes grandes se integra con **Hadoop** (HDFS + MapReduce) mediante **RHadoop** (`rhdfs`, `rmr2`, `rhbase`), **Rhipe** o **Hadoop Streaming**. Hoy se usa más Spark (`sparklyr`) *(complemento)*.

## 2. Ruta de estudio

1. Introducción a R: comandos y objetos
2. ¿Qué necesitas?: instalación, paquetes y entornos
3. Tipos de datos, lectura/escritura y programación
4. Estadística descriptiva y gráficos
5. Estadística predictiva (regresión)
6. Integración de R en Hadoop
7. Way of Work, aplicación profesional y autoevaluación

## 📌 Aplicación profesional

Dos escenarios sirven de hilo conductor en este notebook:

- **Plataforma de domicilios:** tabla de pedidos (ciudad, minutos de entrega, propina). Con R lees el CSV, resumes tiempos por ciudad, graficas la distribución, relacionas distancia con tiempo y estimas el tiempo esperado de un pedido nuevo.
- **Clínica veterinaria:** tabla de citas (especie, edad del paciente, valor de la consulta). Con R comparas el valor por especie (factor), detectas valores atípicos con un boxplot y construyes una función propia para estandarizar indicadores.

Para tu perfil de BI: R es la capa de **análisis estadístico y modelado** que complementa a SQL (extraer y agregar) y a Power BI/DAX (presentar). Ver la tabla de equivalencias en la sección 12.

---

## 3. Introducción a R (temas 1.1 y 1.2)

### 3.1 Qué es R y cómo se usa

🟢 **En palabras simples:** R es un lenguaje hecho para analizar datos. Escribes una orden, R responde, y lo que creas queda guardado en memoria con un nombre, como una variable.

🔵 **Definición técnica:** R es un entorno y lenguaje de cálculo estadístico y gráficos, libre (GNU) y orientado a objetos, derivado del lenguaje S. Sus creadores y su diseño se describen en Ihaka y Gentleman (1996).

- **Consola:** el *prompt* `>` espera una orden. `#` inicia un comentario.
- **Ayuda:** `?mean` o `help("mean")` abre la documentación de una función *(complemento)*.
- **Script `.R`:** archivo de texto con las órdenes en secuencia; es lo reproducible. La consola sirve para probar.

```r
2 + 3 * 4          # 14: precedencia usual
sqrt(16)           # 4
x <- 10            # asignación (también existe = y ->)
x * 2              # 20
```

### 3.2 Objetos (1.2)

🔵 Todo en R es un **objeto**: **nombre + contenido + atributos**. Los dos atributos base son:

| Atributo | Función | Qué devuelve |
|---|---|---|
| Tipo (`mode`) | `mode(x)` | `"numeric"`, `"character"`, `"logical"`, `"complex"`, `"list"`… |
| Longitud | `length(x)` | número de elementos |

*(complemento)* `class()` y `typeof()` dan más detalle: `typeof(1:3)` es `"integer"`, mientras `mode(1:3)` es `"numeric"`. Para un `data.frame`, `mode()` es `"list"` y `class()` es `"data.frame"`.

Los objetos de la sesión forman el **espacio de trabajo** (*workspace*), que puede guardarse en un archivo `.RData`.

```r
ventas <- c(120, 95, 130, 80)
mode(ventas)     # "numeric"
length(ventas)   # 4
ls()             # "ventas"  (lista los objetos)
rm(ventas)       # lo borra
```

💡 **Idea clave:** `<-` guarda el resultado; sin asignar, R solo lo imprime y lo pierde.

🔎 **En un proyecto real:** un objeto es como un CTE de SQL que se queda en memoria y puedes reutilizar. `modelo <- lm(...)` no imprime nada: guarda el análisis completo como objeto, y luego le pides `summary(modelo)` o predicciones.

⚠️ **Errores comunes**
- R **distingue mayúsculas**: `ventas` y `Ventas` son objetos distintos. Si escribes `Ventas` sin haberlo creado: `Error: object 'Ventas' not found`. (`ventas` sigue intacto.)
- Guardar un único workspace para todo mezcla objetos de proyectos distintos; mejor un proyecto/carpeta por análisis.

---

## 4. ¿Qué necesitas? (tema 2)

### 4.1 Instalación y entornos

- **R** se descarga desde **CRAN** (*Comprehensive R Archive Network*), para Windows, macOS y Linux.
- **RStudio** es el entorno de desarrollo (IDE) más usado: editor de scripts, consola, panel de objetos y gráficos y gestor de paquetes. **R Commander** (paquete `Rcmdr`) es una interfaz de menús para quien prefiere no escribir código.
- Regla práctica: trabaja **siempre con scripts `.R`**, no solo en consola.

### 4.2 Paquetes adicionales

El **sistema base** ya trae paquetes (estadística, gráficos, etc.). Lo demás viene de CRAN:

| Paso | Comando | Frecuencia | Qué hace |
|---|---|---|---|
| Instalar | `install.packages("nombre")` | **Una vez** | Descarga e instala en disco |
| Cargar | `library(nombre)` | **Cada sesión** | Activa sus funciones en la sesión actual |

🟢 Como una app: la instalas una vez y la abres cada vez que la usas.

⚠️ Con solo `install.packages()`, las funciones no están disponibles. Con solo `library()` sin haber instalado: `there is no package called 'nombre'`. Observa que `install.packages` lleva el nombre **entre comillas**; `library` normalmente sin ellas.

*(complemento)* `paquete::funcion()` usa una función sin cargar todo el paquete; `update.packages()` actualiza.

---

## 5. Tipos de datos (tema 3)

### 5.1 Las cinco estructuras

| Estructura | Dimensión | ¿Tipos mezclados? | Se crea con |
|---|---|---|---|
| **Vector** | 1D | No (un solo tipo) | `c()` |
| **Factor** | 1D categórico | No (niveles fijos) | `factor()` |
| **Matriz** | 2D | No (un solo tipo) | `matrix()` |
| **Lista** | libre | Sí | `list()` |
| **data.frame** | 2D (tabla) | Sí, **un tipo por columna** | `data.frame()` |

```r
edades <- c(25, 31, 28)                              # vector
ciudad <- factor(c("BAQ", "BOG", "BAQ"))             # factor
m      <- matrix(1:6, nrow = 2, ncol = 3)            # matriz
l      <- list(nombre = "Ana", notas = c(4.5, 3.8))  # lista
df     <- data.frame(id = 1:3, edad = edades, ciudad = ciudad)
str(df)      # estructura de cada columna
```

🔵 **Coerción:** si mezclas tipos en un vector, R convierte al más general (lógico < entero < numérico < texto), sin avisar:

```r
c(10, "x", TRUE)    # "10" "x" "TRUE"   (todo texto)
```

Para conservar los tipos originales, usa **lista** o **data.frame**.

💡 **Una matriz vs un data.frame:** ambas son tablas, pero la matriz exige un solo tipo en todas las celdas; el `data.frame` permite un tipo distinto por columna.

🔎 **BI:** un `data.frame` equivale a una tabla de Snowflake o de Power BI (filas = registros, columnas = campos con tipo). Un **factor** se parece a una columna de dimensión (ciudad, categoría).

### 5.2 Indexación *(complemento)*

```r
edades[2]            # 31
edades[-1]           # 31 28   (todo menos el primero)
edades[edades > 26]  # 31 28   (filtro lógico)
m[1, 2]              # fila 1, columna 2
l$notas              # 4.5 3.8  (por nombre)
l[["notas"]]         # igual
df$edad              # una columna
df[df$edad > 26, ]   # filas que cumplen la condición (equivale a WHERE)
```

### 5.3 Factores en detalle

🟢 **Simple:** un factor es una columna de texto con un **diccionario**: en vez de "BAQ", "BOG", "BAQ", guarda `1, 2, 1` y una tabla de equivalencias.

🔵 **Técnico:** un factor es un vector de enteros con el atributo `levels` (las categorías permitidas). Los niveles se ordenan **alfabéticamente**, no por orden de aparición.

```r
ciudad <- factor(c("BAQ", "BOG", "BAQ", "MDE"))
levels(ciudad)       # "BAQ" "BOG" "MDE"   <- el diccionario
as.integer(ciudad)   # 1 2 1 3             <- lo que guarda por dentro
table(ciudad)        # BAQ 2, BOG 1, MDE 1

f <- factor(c("alto", "bajo", "alto"))
as.integer(f)        # 1 2 1   (alto = 1 y bajo = 2 por orden alfabético)
f[1] <- "medio"      # WARNING: invalid factor level, NA generated
```

**Ventajas frente a texto plano:** (1) **valida**: solo acepta valores de `levels`; (2) **agrupa y ordena**: `table()`, `boxplot()` y `lm()` lo tratan como grupos; (3) **ahorra memoria**; (4) con `ordered = TRUE` representa escalas (bajo < medio < alto).

⚠️ **Errores comunes con factores**
- Asignar un valor fuera de los niveles da **warning y deja `NA`** (no es un error): el script sigue con un dato perdido. Se parece a un `LEFT JOIN` sin coincidencia que devuelve NULL sin quejarse.
- `as.numeric()` sobre un factor numérico devuelve los **códigos**, no los valores: `as.numeric(factor(c("10","20","10")))` da `1 2 1`. Lo correcto: `as.numeric(as.character(x))`.

### 5.4 Valores faltantes (`NA`) *(complemento)*

```r
x <- c(4, NA, 6)
mean(x)                # NA
mean(x, na.rm = TRUE)  # 5
is.na(x)               # FALSE TRUE FALSE
```

---

## 6. Lectura y escritura de datos (3.1 y 3.2)

🔵 `read.table()` lee un archivo de texto a un `data.frame`. `read.csv()` es el atajo para CSV con `,` y punto decimal; `read.csv2()` para CSV con `;` y coma decimal.

| Argumento | Para qué |
|---|---|
| `header = TRUE` | la primera fila son los nombres de columna |
| `sep = ";"` | separador de campos |
| `dec = ","` | separador decimal |
| `stringsAsFactors = FALSE` | no convertir texto a factor *(es el valor por defecto desde R 4.0)* |
| `na.strings = c("", "NA")` | qué cuenta como faltante *(complemento)* |
| `fileEncoding = "UTF-8"` | codificación (tildes y ñ) *(complemento)* |

```r
getwd()                                   # ¿dónde está R parado?
df <- read.csv("ventas.csv", header = TRUE, stringsAsFactors = FALSE)
df <- read.csv2("ventas.csv")             # formato Excel en español (; y ,)
df <- read.table("ventas.txt", header = TRUE, sep = "\t", dec = ".")

head(df); str(df); summary(df)            # primer vistazo

write.csv(df, "ventas_out.csv", row.names = FALSE)
write.table(df, "ventas_out.txt", sep = "\t", row.names = FALSE, quote = FALSE)
```

🔎 **En un proyecto real:** `read.csv` es tu `SELECT` desde un archivo; `write.csv` es tu exportación. Con archivos muy grandes, `data.table::fread()` *(complemento)* es mucho más rápido que `read.csv`.

⚠️ **Errores comunes**
- **Ruta incorrecta:** `cannot open file`. Revisa `getwd()` o usa la ruta completa.
- **Separador/decimal:** un CSV de Excel en español usa `;` y `,`. `read.csv()` asume `,` como separador, no la encuentra y deja toda la fila en **una sola columna**. Solución: `read.csv2()` o `sep = ";", dec = ","`.
- `write.csv` sin `row.names = FALSE` agrega una columna de índices.

---

## 7. Funciones, condicionales, iteraciones y `apply` (3.3)

### 7.1 Funciones propias

```r
cv <- function(x, na.rm = TRUE) {            # coeficiente de variación (%)
  sd(x, na.rm = na.rm) / mean(x, na.rm = na.rm) * 100
}
cv(c(4, 8, 6, 5, 3, 9, 8))                   # 36.9175
```

La función devuelve su **última expresión evaluada** (o lo que pongas en `return()`). Los argumentos pueden tener valores por defecto.

*(Verificación: sd = 2.267787 y media = 6.142857 → 36.92 % (36.9175).)*

### 7.2 Condicionales

```r
if (x > 100) {
  "alto"
} else if (x > 50) {
  "medio"
} else {
  "bajo"
}

df$nivel <- ifelse(df$unidades > 100, "alto", "bajo")   # vectorizado
```

🔵 `if` evalúa **una** condición. Si le pasas un vector (`if (df$unidades > 100)`), en R ≥ 4.2 da error (`the condition has length > 1`). Para columnas completas usa `ifelse()`. En SQL es el `CASE WHEN`; en DAX, el `IF`/`SWITCH`.

### 7.3 Iteraciones

```r
for (i in 1:3) print(i)
i <- 0
while (i < 3) { i <- i + 1 }
# break sale del bucle; next salta a la siguiente vuelta
```

### 7.4 La familia `apply`

Aplican una función a cada elemento sin escribir el bucle:

| Función | Entrada → salida | Ejemplo |
|---|---|---|
| `lapply(x, f)` | lista/vector → **lista** | `lapply(df, class)` |
| `sapply(x, f)` | lista/vector → vector o matriz (simplifica) | `sapply(df[, c("unidades","precio")], cv)` |
| `apply(m, 1 o 2, f)` | matriz → por **filas (1)** o **columnas (2)** | `apply(m, 2, sum)` |
| `tapply(x, grupo, f)` | vector por **grupo** | `tapply(df$unidades, df$ciudad, mean)` |

🔎 **Equivalencias BI:** `tapply(unidades, ciudad, mean)` = `SELECT ciudad, AVG(unidades) FROM df GROUP BY ciudad`. `ifelse` = `CASE WHEN`. `sapply` sobre columnas = una medida reutilizable aplicada a varios campos.

💡 **Por qué vectorizar:** `ifelse` y `sapply` operan sobre el vector completo en una pasada, sin índices ni resultado acumulado: menos líneas, menos errores y normalmente más rápido que un `for` con `if`.

---

## 8. Estadística descriptiva (tema 4)

### 8.1 Funciones principales

| Familia | Funciones |
|---|---|
| Centro | `mean()`, `median()`, moda (ver abajo) |
| Dispersión | `var()`, `sd()`, `range()`, `quantile()`, `fivenum()`, `IQR()` *(complemento)* |
| Relación | `cov()`, `cor()` |
| Resumen | `summary()`, `table()`, `prop.table()` *(complemento)* |

### 8.2 Ejemplo numérico (verificado con Python)

```r
x <- c(4, 8, 6, 5, 3, 9, 8)

mean(x)       # 6.142857
median(x)     # 6
var(x)        # 5.142857   (divide por n-1)
sd(x)         # 2.267787
quantile(x)   # 0%=3  25%=4.5  50%=6  75%=8  100%=9
fivenum(x)    # 3 4.5 6 8 9
summary(x)    # Min 3, 1stQu 4.5, Median 6, Mean 6.143, 3rdQu 8, Max 9
names(sort(table(x), decreasing = TRUE))[1]   # "8"  (la moda)
```

| Medida | Valor |
|---|---|
| Media | 6.142857 |
| Mediana | 6 |
| Varianza muestral (n−1) | 5.142857 |
| Desviación estándar | 2.267787 |
| Varianza poblacional (n) | 4.408163 *(R no la da directamente)* |
| Moda | 8 |

### 8.3 Puntos finos

- **`var()` y `sd()` usan n−1** (muestrales), como `VAR.S`/`STDEV.S` en Excel/DAX, no `VAR.P`. **Por qué:** la media muestral se calcula con los mismos datos, así que las desviaciones respecto a ella salen más pequeñas que respecto a la media real; dividir por n **subestima** la varianza poblacional, y n−1 (un grado de libertad "gastado" al estimar la media) corrige ese sesgo. Prueba: `var(5)` da `NA`.
- **La moda no tiene función base.** `mode(x)` devuelve el **tipo** del objeto (`"numeric"`), no la moda. Para la moda: `table()` (como arriba) o `modeest::mfv()`.
- **Media vs mediana ante atípicos:** si agregas 100 a `x`, la media pasa de 6.14 a **17.875** y la mediana solo a **7**. La mediana es robusta; el boxplot muestra el valor atípico.
- **`fivenum` vs `quantile`:** `fivenum` usa los *hinges* de Tukey y `quantile` interpola (tipo 7 por defecto); pueden diferir en otros conjuntos de datos. Aquí coinciden.
- **Valores faltantes:** `mean(x, na.rm = TRUE)`.

### 8.4 Correlación y covarianza

`cov(x, y)` indica la dirección de la relación pero depende de las unidades; `cor(x, y)` es la correlación de Pearson, entre −1 y 1 y **sin unidades**.

---

## 9. Gráficos básicos

| Función | Para qué | Tipo de variable |
|---|---|---|
| `plot(x, y)` | dispersión de dos variables numéricas | numérica vs numérica |
| `hist(x)` | distribución | numérica |
| `boxplot(x)` / `boxplot(y ~ g)` | mediana, cuartiles, atípicos; comparar grupos | numérica (por grupo) |
| `barplot(table(g))` | frecuencias | categórica |
| `pie(table(g))` | proporciones | categórica |

```r
hist(df$minutos, main = "Distribución del tiempo de entrega", xlab = "Minutos")
boxplot(minutos ~ ciudad, data = df)         # compara ciudades y revela atípicos
barplot(table(df$ciudad))
plot(df$distancia, df$minutos); abline(lm(minutos ~ distancia, data = df))
par(mfrow = c(1, 2))                         # dos gráficos lado a lado
```

💡 **Conexión con Visualización (UD01 de Presentación y Visualización de Datos):** según Tufte, un buen gráfico maximiza ideas con mínima tinta. Por eso, para comparar categorías conviene `barplot` ordenado antes que `pie`, sobre todo con más de 4–5 categorías. Ver [UD01 de Visualización](../../T4-Visualizacion-Datos/notebooks/UD01-Conceptos-Generales.md).

*(complemento)* Más adelante se suele pasar a `ggplot2` para gráficos más cuidados; los gráficos base de esta unidad sirven para explorar rápido.

---

## 10. Estadística predictiva: regresión lineal (tema 4)

🟢 **Simple:** trazas una recta que describe cómo cambia `y` cuando cambia `x`, y la usas para estimar valores nuevos.

🔵 **Técnico:** `lm(y ~ x)` ajusta `y = a + b·x` por **mínimos cuadrados**. `y ~ x` se lee "y explicada por x". Con varias variables: `y ~ x1 + x2`.

### 10.1 Ejemplo numérico (verificado con Python)

```r
x <- 1:5
y <- c(2, 4, 5, 4, 5)

cov(x, y)                 # 1.5
cor(x, y)                 # 0.7745967

modelo <- lm(y ~ x)
coef(modelo)              # (Intercept) 2.2    x 0.6
summary(modelo)$r.squared # 0.6
residuals(modelo)         # -0.8  0.6  1.0 -0.6 -0.2

predict(modelo, newdata = data.frame(x = 6))   # 5.8
```

| Resultado | Valor | Lectura |
|---|---|---|
| Pendiente | 0.6 | por cada unidad que sube x, y sube en promedio 0.6 |
| Intercepto | 2.2 | valor estimado de y cuando x = 0 (aquí x solo va de 1 a 5, así que no tiene interpretación práctica) |
| `cor` | 0.7746 | relación lineal positiva y moderadamente fuerte |
| R² | 0.6 | la recta explica el 60 % de la variabilidad de y (SSE 2.4 de SST 6) |
| Residuos | suman 0 | diferencia entre lo real y lo estimado |

**Relación clave:** en regresión simple, **R² = r²** (0.7746² = 0.6). La correlación dice qué tan juntas se mueven las variables; R² dice cuánto explica el modelo.

### 10.2 Cuidados

- **Extrapolar:** el modelo se ajustó con x entre 1 y 5. Predecir en x = 50 daría 2.2 + 0.6·50 = 32.2, pero no hay evidencia de que la relación siga siendo lineal tan lejos, mientras los datos de y van de 2 a 5. R siempre devuelve un número; que esté respaldado por los datos es otra cosa.
- **Correlación ≠ causalidad.**
- En `predict`, `newdata` debe tener una columna con **el mismo nombre** que usaste en `lm` (`x`).
- Supuestos del modelo (linealidad, independencia, varianza constante, residuos normales): ver [UD04 de ADME — Regresión Lineal](../../T2-Analisis-Datos-Metodos-Estadisticos/notebooks/UD04-Regresion-Lineal.md), que ya los desarrolla.

🔎 **En un proyecto real:** es la línea de tendencia de un gráfico de dispersión en Power BI o `SLOPE`/`INTERCEPT`/`FORECAST.LINEAR` en Excel. Ejemplo: relacionar la distancia del pedido con el tiempo de entrega y estimar el tiempo de un pedido nuevo (dentro del rango de distancias observado).

---

## 11. Integración de R en Hadoop (tema 5)

### 11.1 Por qué hace falta

🟢 R carga los datos en la **memoria de tu computador**; cuando son demasiado grandes ya no caben. Hadoop reparte los datos y el trabajo entre muchas máquinas. La integración permite escribir la lógica en R y que Hadoop la ejecute en paralelo.

🔵 **MapReduce** (Dean y Ghemawat, 2004):

| Fase | Qué hace |
|---|---|
| **Map** | cada nodo procesa su porción de datos y emite pares `(clave, valor)` |
| **Shuffle & sort** | Hadoop agrupa y ordena los pares por clave (lo hace el sistema, no tú) |
| **Reduce** | recibe todos los valores de una clave y los combina |

**HDFS** almacena (archivos distribuidos en bloques y replicados); **MapReduce** procesa. Para un archivo de 500 GB, `read.csv()` no sirve porque carga todo en la RAM de una sola máquina; Hadoop parte el archivo en bloques entre nodos, procesa cada bloque en paralelo donde ya está guardado y tolera fallos gracias a la replicación. Más sobre Hadoop en [T1 · Big Data, UD9-10](../../T1-BigData-Datos-Masivos/notebooks/UD09-10-Hadoop-Admin.md).

### 11.2 Opciones de integración (según la guía)

| Opción | Qué es |
|---|---|
| **RHadoop** | conjunto de paquetes: **`rhdfs`** (acceso a HDFS desde R: listar, leer, escribir), **`rmr2`** (escribir trabajos MapReduce con funciones `map` y `reduce` en R), **`rhbase`** (acceso a HBase). Requieren `rJava` y `RJSONIO` |
| **Rhipe** | alternativa para integrar R y Hadoop (*R and Hadoop Integrated Programming Environment*) |
| **Hadoop Streaming** | Hadoop ejecuta cualquier programa que lea de `stdin` y escriba en `stdout`, incluidos scripts de R |

`rhdfs` es **almacenamiento**; `rmr2` es **cómputo**.

### 11.3 Ejemplo 1 — Hadoop Streaming (conteo de palabras)

```r
# mapper.R: emite "palabra<TAB>1" por cada palabra
#!/usr/bin/env Rscript
con <- file("stdin", open = "r")
while (length(line <- readLines(con, n = 1)) > 0) {
  words <- strsplit(tolower(line), "[^a-z]+")[[1]]
  for (w in words[words != ""]) cat(w, "\t1\n", sep = "")
}
close(con)
```

```r
# reducer.R: las líneas llegan agrupadas y ordenadas por palabra
#!/usr/bin/env Rscript
con <- file("stdin", open = "r")
actual <- NULL; suma <- 0
while (length(line <- readLines(con, n = 1)) > 0) {
  p <- strsplit(line, "\t")[[1]]
  if (!is.null(actual) && p[1] != actual) {
    cat(actual, "\t", suma, "\n", sep = ""); suma <- 0
  }
  actual <- p[1]; suma <- suma + as.numeric(p[2])
}
if (!is.null(actual)) cat(actual, "\t", suma, "\n", sep = "")
```

Se lanza con el JAR de Hadoop Streaming (la ruta cambia según la instalación), indicando `-input`, `-output`, `-mapper` y `-reducer`.

**Verificación de la lógica (simulada en Python, no en R):** con las líneas `"El gato y el perro"` y `"el Perro come"`, el mapper emite un par por palabra, el *shuffle & sort* los ordena y el reducer suma:

| palabra | total |
|---|---|
| come | 1 |
| el | 3 |
| gato | 1 |
| perro | 2 |
| y | 1 |

⚠️ **Matices:** (1) el reducer **depende** de que Hadoop entregue las líneas ordenadas por clave; sin eso, los totales salen mal. (2) `[^a-z]+` parte las palabras con tilde o ñ; una alternativa es `"[^[:alpha:]]+"` (depende de la configuración regional; probar en RStudio).

### 11.4 Ejemplo 2 — `rmr2`

```r
library(rmr2); library(rhdfs); hdfs.init()

datos <- to.dfs(1:1000)                   # sube datos a HDFS
res <- mapreduce(
  input  = datos,
  map    = function(k, v) keyval(v %% 10, 1),
  reduce = function(k, vv) keyval(k, sum(vv))
)
from.dfs(res)                             # claves 0..9, cada una con 100
```

*(Verificación de la lógica en Python: de 1 a 1000, cada residuo módulo 10 aparece 100 veces.)*

🔎 **En un proyecto real:** MapReduce es un **`GROUP BY` distribuido**: map = leer y etiquetar con la clave, reduce = agregar. En Snowflake lo resuelve el motor con SQL; aquí tú escribes las dos fases.

### 11.5 Contexto actual *(complemento — no está en la guía)*

RHadoop quedó casi sin mantenimiento: las novedades de su wiki llegan hasta 2015. En la práctica actual, R con datos masivos suele pasar por **Spark** con el paquete `sparklyr`, o delega la consulta al motor con `dbplyr` (por ejemplo, contra Snowflake). Conviene conocer RHadoop por el **concepto**, no como herramienta de moda.

---

## 🗺️ Way of Work — Exploración y regresión simple en R

Checklist reutilizable cada vez que recibes una tabla nueva y quieres entenderla y, si procede, modelar una relación.

| # | Paso | Comando típico | Qué verificar |
|---|---|---|---|
| 1 | **Importar y verificar** | `getwd()`, `read.csv()`/`read.csv2()`, `head()`, `str()` | ruta, separador/decimal, número de filas y columnas |
| 2 | **Revisar tipos y faltantes** | `str()`, `is.na()`, `factor()` | categorías como factor; números como numéricos; cuántos `NA` |
| 3 | **Resumir** | `summary()`, `sd()`, `table()` | centro, dispersión y frecuencias; diferencias entre media y mediana |
| 4 | **Graficar** | `hist()`, `boxplot(y ~ g)`, `barplot()` | forma de la distribución y valores atípicos |
| 5 | **Relacionar** | `cor()`, `plot(x, y)` | ¿hay relación lineal?; ojo con atípicos y correlación ≠ causalidad |
| 6 | **Modelar** | `lm(y ~ x)`, `summary()` | pendiente, R², significancia |
| 7 | **Validar y comunicar** | `residuals()`, `predict()` con `newdata` | residuos sin patrón; **no extrapolar**; guardar con `write.csv(row.names = FALSE)` |

**Ejemplo ilustrativo (plataforma de domicilios):** importas pedidos → conviertes `ciudad` a factor → `summary` y `sd` de minutos → `boxplot(minutos ~ ciudad)` muestra que una ciudad tiene atípicos → `cor(distancia, minutos)` → `lm(minutos ~ distancia)` → estimas el tiempo de un pedido de 4 km (dentro del rango de distancias observado) y exportas el resumen.

---

## 12. Aplicación en BI: R frente a SQL y DAX

| Tarea | R | SQL | DAX / Power BI |
|---|---|---|---|
| Leer datos | `read.csv()` | `SELECT … FROM` | Obtener datos |
| Filtrar filas | `df[df$edad > 28, ]`, `subset()` | `WHERE` | `FILTER` |
| Agrupar y promediar | `tapply(x, g, mean)` | `GROUP BY` + `AVG` | `AVERAGEX`, matriz visual |
| Condicional | `ifelse()` | `CASE WHEN` | `IF`, `SWITCH` |
| Unir tablas | `merge(a, b, by = "id")` *(complemento)* | `JOIN` | relaciones del modelo |
| Desv. estándar muestral | `sd()` | `STDDEV_SAMP` *(complemento)* | `STDEV.S` |
| Tendencia | `lm()` + `predict()` | — | línea de tendencia (panel Analytics del visual de dispersión) |

R aporta lo que SQL y DAX hacen peor: **modelado estadístico y análisis exploratorio flexible**. Los resultados (por ejemplo, un segmento o una predicción) pueden volver a Snowflake como una columna y consumirse en Power BI.

## 13. Errores comunes (resumen)

| Error | Causa / solución |
|---|---|
| `object 'x' not found` | mayúsculas/minúsculas o objeto no creado |
| `there is no package called…` | falta `install.packages()` |
| Todo en una sola columna al leer CSV | usa `read.csv2()` o `sep`/`dec` |
| `c(1, "a", TRUE)` pasa todo a texto | usa lista o `data.frame` |
| `NA` al asignar a un factor | valor fuera de `levels` (solo warning) |
| `as.numeric(factor)` da `1 2 1` | usa `as.numeric(as.character(x))` |
| `if` con vector | usa `ifelse()` |
| `mode(x)` no da la moda | usa `table()` o `modeest::mfv()` |
| `mean(x)` da `NA` | `na.rm = TRUE` |
| Predecir fuera del rango de x | extrapolación: sin respaldo en los datos |

## 14. Autoevaluación de la Fase 1 (preguntas y respuestas clave)

**Bloque 1 (objetos y paquetes)**
1. ¿Atributos base de un objeto? → tipo (`mode()`) y longitud (`length()`).
2. `ventas` vs `Ventas` → R distingue mayúsculas; da `Error: object 'Ventas' not found`.
3. `install.packages()` vs `library()` → instalar una vez (disco) vs cargar en cada sesión; se necesitan ambas.

**Bloque 2a (estructuras)**
1. `c(10, "x", TRUE)` → vector de texto; usar lista o `data.frame` para conservar tipos.
2. Matriz vs `data.frame` → un solo tipo vs un tipo por columna.
3. Ventaja del factor → valida categorías, agrupa/ordena y ahorra memoria; no es solo "texto".
4. `as.integer(factor(c("alto","bajo","alto")))` → `1 2 1` (niveles alfabéticos); `f[1] <- "medio"` → warning y `NA`.

**Bloque 2b (lectura y programación)**
1. CSV de Excel en español en una sola columna → separador `;` y decimal `,`; `read.csv2()` o `sep`/`dec`.
2. `tapply(df$unidades, df$ciudad, mean)` → promedio de unidades por ciudad (`GROUP BY`/`AVG`).
3. `ifelse` frente a `for` + `if` → vectorizado y más claro; `if` no admite vectores.

**Bloque 3 (descriptiva y predictiva)**
1. `var()` usa n−1 → corrige el sesgo por estimar la media (`VAR.S`).
2. Atípico (100) → se mueve más la media; el boxplot lo muestra.
3. `mode(x)` → devuelve el tipo; la moda sale con `table()` o `modeest`.
4. `cor = 0.77` y `R² = 0.6` → R² = r²; fuerza de la relación vs proporción explicada.
5. Pendiente/intercepto → cambio promedio por unidad de x / valor en x = 0 (sin sentido práctico si 0 está fuera del rango).
6. Predecir en x = 50 → extrapolación.

**Bloque 4 (Hadoop)**
1. Mapper emite `(palabra, 1)`; reducer suma por palabra; entre ambos, *shuffle & sort*.
2. `rhdfs` accede a HDFS; `rmr2` escribe MapReduce en R.
3. Archivo de 500 GB → no cabe en RAM; Hadoop reparte bloques, paraleliza y replica.

## 🧠 Lo que debes recordar

1. Todo en R es un **objeto** (nombre, contenido, atributos); `<-` asigna, `ls()` lista, `rm()` borra; distingue mayúsculas.
2. **`install.packages()` una vez, `library()` cada sesión.** Trabaja con scripts `.R`.
3. Vector y matriz = un solo tipo; lista y `data.frame` = tipos mezclados (un tipo por columna en el `data.frame`).
4. **Factor** = enteros + `levels`; valores fuera de los niveles → `NA` con warning; `as.numeric(as.character(f))` para recuperar números.
5. Antes de culpar al archivo, revisa **`getwd()` y separador/decimal**; `read.csv2()` para formato latino.
6. Prefiere `ifelse` y la familia `apply` a los bucles; `tapply` = `GROUP BY`.
7. `var`/`sd` son **muestrales (n−1)**; la **moda** no es `mode()`; con atípicos, la mediana es más robusta que la media.
8. `lm(y ~ x)`: **R² = r²** en regresión simple; no extrapoles; correlación ≠ causalidad.
9. **MapReduce** = map → shuffle & sort → reduce (un `GROUP BY` distribuido); `rhdfs` = almacenamiento, `rmr2` = cómputo.
10. RHadoop es útil para entender el concepto; hoy el camino habitual es Spark (`sparklyr`) o delegar al motor (`dbplyr`).

## Referencias (APA 6 — confirmar en el campus la edición exigida para las entregas)

**Bibliografía oficial de la unidad** (consultar para ampliar; no se leyó su contenido completo aquí):

Cayuela, L., & de la Cruz, M. (2022). *Análisis de datos ecológicos en R*. **[verificar editorial y datos completos]**

Palacio, Apodaca, & Crisci (2020). *Análisis multivariado para datos biológicos*. **[verificar iniciales, subtítulo y editorial: la lista del PDF salió ilegible]**

**Recursos de la unidad** (títulos tal como aparecen en el campus): "Ventajas de R como herramienta para el análisis y visualización de datos en Ciencias Sociales"; "Big Data, análisis de datos en la nube"; "Big Data: una exploración de investigaciones, tecnologías y casos de aplicación".

**Complementos verificados** *(no son material oficial)*:

Dean, J., & Ghemawat, S. (2004). MapReduce: Simplified data processing on large clusters. In *Proceedings of the 6th Symposium on Operating Systems Design and Implementation (OSDI '04)* (pp. 137–150).

Ihaka, R., & Gentleman, R. (1996). R: A language for data analysis and graphics. *Journal of Computational and Graphical Statistics, 5*(3), 299–314.

Wickham, H. (2014). Tidy data. *Journal of Statistical Software, 59*(10), 1–23.

Wickham, H., Çetinkaya-Rundel, M., & Grolemund, G. (2023). *R for data science* (2nd ed.). O'Reilly Media. https://r4ds.hadley.nz

*Pendiente de verificar antes de citar:* R Core Team, "An Introduction to R"; White (2015), *Hadoop: The Definitive Guide* (4th ed.).
