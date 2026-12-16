# UD04 · ggplot2 como librería — Lenguaje R (T4)
#
# AVISO: este script NO se ejecutó al prepararlo (R no está disponible en mi
# entorno de trabajo). Córrelo en RStudio. Usa solo datasets incluidos en R
# (mtcars), así que no necesita archivos externos.
#
# Idea: un gráfico se construye por capas, sumadas con "+".

library(tidyverse)   # carga ggplot2, dplyr, readr...

# 1. Datos + mapeo (aes) + geometría
ggplot(mtcars, aes(x = wt, y = mpg)) +
  geom_point()

# 2. Una tercera variable al color (DENTRO de aes: mapea una variable)
ggplot(mtcars, aes(x = wt, y = mpg, color = factor(cyl))) +
  geom_point()

# 3. Color fijo (FUERA de aes: un valor para todos los puntos)
ggplot(mtcars, aes(x = wt, y = mpg)) +
  geom_point(color = "steelblue")

# 4. Línea de tendencia: geom_smooth (geom_line solo UNE puntos en orden de x)
ggplot(mtcars, aes(x = wt, y = mpg)) +
  geom_point() +
  geom_smooth(method = "lm")

# 5. Facetas, etiquetas y tema
ggplot(mtcars, aes(x = wt, y = mpg)) +
  geom_point() +
  facet_wrap(~ cyl) +
  labs(x = "Peso (miles de libras)", y = "Millas por galón") +
  theme_minimal()

# 6. Histograma (conecta con Viz UD04)
ggplot(mtcars, aes(x = mpg)) +
  geom_histogram(binwidth = 4, boundary = 10, color = "white")

# 7. Resumen que usaba la app Shiny de la guía (consumo medio por cilindros)
mtcars |>
  group_by(cyl) |>
  summarise(n = n(), mpg_medio = mean(mpg))
# El pipe |> exige R >= 4.1 (verifica con R.version.string).
