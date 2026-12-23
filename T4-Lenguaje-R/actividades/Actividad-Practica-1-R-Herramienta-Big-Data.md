# R como herramienta Big Data

*Fredys Agustin Caballero Soto — Maestría en Ciencia de Datos, Universidad DaVinci*

> **Actividad Práctica 1 — Descubrimiento de Conocimiento con Lenguaje R (T4, semana 5).** Versión del documento entregado, con el enunciado tal cual. El código R **no se ejecutó** al prepararlo (R no está disponible en mi entorno de trabajo); las cifras de los ejemplos se recalcularon en Python. Confírmalas en RStudio.

**Objetivo general:** Conocer las características principales sobre R como herramienta Big Data.

**Desarrollo de la actividad:** El/la alumno/a debe responder a las siguientes preguntas sobre R como herramienta Big Data adecuadamente.

## 1. ¿Qué es R?

### Respuesta

**R** es un lenguaje y un entorno para el cálculo estadístico y la generación de gráficos (R Core Team, 2026; Universidad DaVinci, s. f.). Es un software libre que implementa un dialecto del lenguaje S, desarrollado en los Laboratorios Bell (Venables et al., 2026). Lo crearon Ross Ihaka y Robert Gentleman en la Universidad de Auckland (Ihaka & Gentleman, 1996) y hoy lo mantiene el R Core Team (Universidad DaVinci, s. f.).

Estas son sus características principales:

| Característica | Qué significa | Ejemplo sencillo |
|---|---|---|
| Hecho para estadística | Nació en el ámbito académico para el análisis estadístico y desde el inicio incluye muchos algoritmos de aprendizaje automático (Universidad DaVinci, s. f.) | Ajustar una regresión con una sola función |
| Orientado a objetos | Casi todo es un objeto con nombre, tipo y longitud: datos, funciones y también los resultados de un análisis (Universidad DaVinci, s. f.) | Guardar un modelo en una variable para usarlo después |
| Extensible con paquetes | El sistema base se amplía con paquetes; CRAN, el repositorio oficial, ofrece más de 22 000 (CRAN, s. f.) | Paquetes para conectar bases de datos o generar informes |
| Gratuito y multiplataforma | Funciona en Windows, macOS y Linux (Universidad DaVinci, s. f.) | El mismo script corre en el equipo de cualquier analista |
| Funciones vectorizadas | Opera sobre vectores completos; la guía recomienda la familia *apply* antes que los bucles (Universidad DaVinci, s. f.) | Calcular una columna entera sin recorrerla fila por fila |

## 2. Describe los diferentes tipos de datos.

### Respuesta

R maneja **tipos básicos**, que guardan valores simples, y **estructuras de datos**, que agrupan esos valores (Universidad DaVinci, s. f.). Todo objeto tiene un tipo y una longitud, que se consultan con *mode()* y *length()*. Los tipos básicos son:

| Tipo | Qué guarda | Ejemplo | Se verifica con |
|---|---|---|---|
| Numérico | Números, enteros (*integer*) o con decimales (*double*) (Wickham, 2019) | 25; 3.14 | is.numeric() |
| Carácter | Texto; cada elemento es una cadena (Wickham, 2019) | "Ana" | is.character() |
| Lógico | Valores booleanos | TRUE, FALSE | is.logical() |
| Complejo y raw | Números complejos y bytes; se usan poco en análisis de datos (Wickham, 2019) | 2+3i | is.complex() |

Las **estructuras de datos** combinan esos tipos:

| Estructura | Qué es | Ejemplo | Equivalente en BI |
|---|---|---|---|
| Vector | Colección ordenada de elementos del mismo tipo | c(2, 4, 6) | Una columna |
| Factor | Vector que clasifica en categorías discretas, nominales u ordinales (Universidad DaVinci, s. f.) | factor(c("bajo", "alto")) | Columna categórica |
| Matriz | Vector con un atributo de dimensión, de filas y columnas; un solo tipo de dato | matrix(1:6, nrow = 2) | Tabla numérica |
| Array | Matriz de tres o más dimensiones | array(1:24, dim = c(2, 3, 4)) | Cubo de datos |
| Lista | Colección ordenada de objetos de distinto tipo y longitud | list(nombre = "Ana", edades = c(25, 31)) | Registro con campos mixtos |
| Data frame | Tabla donde las filas son observaciones y las columnas, variables de distinto tipo; es el tipo más usado con datos experimentales (Universidad DaVinci, s. f.) | data.frame(id = 1:3, ventas = c(120.5, 98, 143)) | Tabla de Power BI o de Snowflake |

Un vector no mezcla tipos: si se combinan, R convierte todo al más general. Por ejemplo, *c(1, "a", TRUE)* queda como texto. Por su construcción interna, un factor se apoya en un vector de enteros y un data frame en una lista de vectores de igual longitud (Wickham, 2019).

```r
edad    <- c(25, 31, 18)     # vector numérico
cliente <- "Ana"             # carácter
activo  <- TRUE              # lógico
class(edad); class(cliente); class(activo)   # "numeric" "character" "logical"

df <- data.frame(id = 1:3,
                 ciudad = c("Bogotá", "Cali", "Medellín"),
                 ventas = c(120.5, 98, 143))
str(df)    # muestra el tipo de cada columna
```

## 3. Describe la estadística descriptiva y predictiva con R.

### Respuesta

La **estadística descriptiva** recoge, presenta y caracteriza un conjunto de datos mediante tablas, gráficos y medidas resumen (Universidad DaVinci, s. f.). Corresponde al análisis exploratorio de datos, que Tukey (1977) impulsó y que en R combina visualización y transformación (Wickham et al., 2023). La **estadística predictiva** analiza datos actuales e históricos con técnicas de modelización, aprendizaje automático y minería de datos para predecir el futuro o eventos desconocidos (Universidad DaVinci, s. f.). Si la primera describe lo que ya ocurrió, la segunda estima lo que es probable que ocurra.

| Aspecto | Descriptiva | Predictiva |
|---|---|---|
| Pregunta | ¿Cómo son los datos que tengo? | ¿Qué valor tendrá una observación nueva? |
| Herramientas en R | mean(), median(), var(), sd(), range(), quantile(), cor(), summary(), table() | lm(), predict() y, en general, modelos de aprendizaje estadístico (James et al., 2021) |
| Gráficos | hist(), boxplot(), barplot(), pie(), plot() (Universidad DaVinci, s. f.) | Valores observados frente a valores predichos |
| Resultado | Resumen de los datos de la muestra | Un modelo y sus predicciones |

**Estadística descriptiva con R.** Las medidas se agrupan por lo que describen. En tendencia central están *mean()* y *median()*; en dispersión, *range()*, *var()*, *sd()* y *quantile()*; en relación entre variables, *cov()* y *cor()*. Funciones como *summary()* y *fivenum()* entregan varias medidas a la vez, y *table()* arma tablas de frecuencias (Universidad DaVinci, s. f.). R base no trae una función para la moda: *mode()* devuelve el modo de almacenamiento del objeto, no el valor más frecuente (R Core Team, s. f.), y la guía propone *mfv()* del paquete *modeest*. Para ver la distribución se usan el histograma, el diagrama de caja y el de barras.

```r
ventas <- c(120, 98, 143, 110, 98, 175, 130)
mean(ventas)       # 124.86
median(ventas)     # 120
sd(ventas)         # 27.56
quantile(ventas)   # 98, 104, 120, 136.5, 175
names(which.max(table(ventas)))   # "98", el valor más repetido
summary(ventas)
boxplot(ventas)
```

**Estadística predictiva con R.** La técnica más usada es la regresión, que explica una variable respuesta Y en función de una o más variables explicativas X: simple si hay una sola X y múltiple si hay varias. Se ajusta con *lm(Y ~ X1 + X2)* y se usa para predecir con *predict()* (Universidad DaVinci, s. f.). En este contexto, predecir es estimar Y para valores nuevos de X, algo distinto de explicar cómo se relacionan las variables, y el modelo se evalúa con datos que no se usaron para ajustarlo (James et al., 2021). Más allá de la regresión, R cubre clasificación, árboles, máquinas de vectores de soporte y agrupamiento (James et al., 2021). Con volúmenes grandes, *sparklyr* permite entrenar modelos a escala en Spark (sparklyr, s. f.).

```r
horas <- 1:8                                  # datos de ejemplo inventados
nota  <- c(52, 55, 61, 64, 70, 72, 79, 83)
modelo <- lm(nota ~ horas)
coef(modelo)      # intercepto 46.86 y pendiente 4.48
summary(modelo)   # R-cuadrado: 0.992
predict(modelo, data.frame(horas = 9))   # 87.14
```

La pendiente indica que cada hora adicional de estudio se asocia con unos 4,5 puntos más de nota. Con estos datos el ajuste es casi perfecto, algo poco común con datos reales.

## Referencias

CRAN. (s. f.). *Contributed packages*. The Comprehensive R Archive Network. Recuperado el 21 de diciembre de 2026, de https://cran.r-project.org/web/packages/

Ihaka, R., & Gentleman, R. (1996). R: A language for data analysis and graphics. *Journal of Computational and Graphical Statistics, 5*(3), 299–314. https://doi.org/10.1080/10618600.1996.10474713

James, G., Witten, D., Hastie, T., & Tibshirani, R. (2021). *An introduction to statistical learning: With applications in R* (2.ª ed.). Springer. https://doi.org/10.1007/978-1-0716-1418-1

R Core Team. (s. f.). *mode: The (storage) mode of an object* [Documentación de R]. https://search.r-project.org/R/refmans/base/html/mode.html

R Core Team. (2026). *R: A language and environment for statistical computing*. R Foundation for Statistical Computing. https://doi.org/10.32614/R.manuals

sparklyr. (s. f.). *sparklyr: R interface for Apache Spark* [Repositorio de software]. GitHub. https://github.com/sparklyr/sparklyr

Tukey, J. W. (1977). *Exploratory data analysis*. Addison-Wesley.

Universidad DaVinci. (s. f.). *R como herramienta para big data* [Material de la Unidad 1]. Descubrimiento de Conocimiento con Lenguaje R. LMS Universidad DaVinci. https://lms.udavinci.edu.mx

Venables, W. N., Smith, D. M., & R Core Team. (2026). *An introduction to R* (Versión 4.6.2). https://cran.r-project.org/doc/manuals/r-release/R-intro.html

Wickham, H. (2019). *Advanced R* (2.ª ed.). Chapman & Hall/CRC. https://adv-r.hadley.nz/

Wickham, H., Çetinkaya-Rundel, M., & Grolemund, G. (2023). *R for data science: Import, tidy, transform, visualize, and model data* (2.ª ed.). O'Reilly Media. https://r4ds.hadley.nz/
