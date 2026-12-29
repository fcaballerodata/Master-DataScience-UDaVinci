# UD07 · Leyendas en ggplot2 — Descubrimiento de Conocimiento con Lenguaje R (T4)
#
# AVISO: este código NO se ejecutó en mi entorno de trabajo (R no está disponible).
# Córrelo en RStudio. Usa solo `airquality`, que viene con R
# (Ozone en ppb, Temp en °F, Month 5 a 9, Day 1 a 31).
# La guía de la unidad usa el dataset `chic`, que no tenemos; su código es una
# adaptación del tutorial de Scherer (2019).
#
# Necesita ggplot2 >= 3.5.0 para `legend.position = "inside"` (en versiones
# anteriores las coordenadas iban directamente en `legend.position`).
# Para la fuente "Playfair" (sección 6) hace falta showtext y conexión a internet.

library(tidyverse)

aq <- airquality |>
  mutate(Mes = factor(Month, levels = 5:9,
                      labels = c("Mayo", "Junio", "Julio", "Agosto", "Septiembre")),
         Fecha = as.Date(paste(1973, Month, Day, sep = "-")))

base <- ggplot(aq, aes(x = Fecha, y = Temp, color = Mes)) +
  geom_point() +
  labs(x = "Fecha", y = "Temperatura (°F)")

# ---- 1. Por defecto: asignar una variable a una estética crea la leyenda ----
base                      # el título de la leyenda es el nombre de la estética: "Mes"

# ---- 2. Apagar la leyenda ----
base + theme(legend.position = "none")          # quita TODAS las leyendas

# Quitar solo una de dos leyendas (color y forma):
ggplot(aq, aes(Fecha, Temp, color = Mes, shape = Mes)) +
  geom_point() +
  guides(color = "none")                         # queda la leyenda de las formas
# Equivalente: scale_color_discrete(guide = "none")

# ---- 3. Quitar el título de la leyenda ----
base + theme(legend.title = element_blank())
base + labs(color = NULL)                        # mismo resultado, desde labs()
# Otra forma: scale_color_discrete(name = NULL)

# ---- 4. Posición ----
# Valores: "top", "right" (defecto), "bottom", "left", "none" e "inside"
base + theme(legend.position = "top")

# Dentro del panel (ggplot2 >= 3.5.0): coordenadas relativas de 0 a 1
base + theme(legend.position = "inside",
             legend.position.inside = c(.15, .85),
             legend.background = element_rect(fill = "transparent"))

# ---- 5. Dirección ----
base +
  theme(legend.position = "inside", legend.position.inside = c(.5, .97),
        legend.background = element_rect(fill = "transparent")) +
  guides(color = guide_legend(direction = "horizontal"))

# ---- 6. Estilo del título de la leyenda ----
base + theme(legend.title = element_text(color = "chocolate", size = 14, face = "bold"))
# Con fuente Google (la guía usa "Playfair"):
# library(showtext); font_add_google("Playfair Display", "playfair"); showtext_auto()
# base + theme(legend.title = element_text(family = "playfair", color = "chocolate",
#                                          size = 14, face = "bold"))

# ---- 7. Cambiar el texto del título de la leyenda ----
base + labs(color = "Mes del año")                                  # la forma más fácil
base + scale_color_discrete(name = "Mes\ndel año")                  # "\n" = salto de línea
base + guides(color = guide_legend("Mes del año"))

# ---- 8. Orden de las claves: se cambian los niveles del factor ----
aq2 <- aq |> mutate(Mes = fct_rev(Mes))        # de Septiembre a Mayo
ggplot(aq2, aes(Fecha, Temp, color = Mes)) + geom_point() +
  labs(x = "Fecha", y = "Temperatura (°F)")
# Alternativa sin tocar los datos: scale_color_discrete(breaks = c("Septiembre", ..., "Mayo"))

# ---- 9. Cambiar las etiquetas ----
# MEJOR por nombre: no depende del orden de los niveles
base + scale_color_discrete(
  name = "Estación:",
  labels = c("Mayo" = "may", "Junio" = "jun", "Julio" = "jul",
             "Agosto" = "ago", "Septiembre" = "sep"))
# Por posición también funciona, pero SOLO si el vector sigue el orden actual de los niveles:
# labels = c("may", "jun", "jul", "ago", "sep")

# ---- 10. Fondo de las claves (legend.key) ----
base + theme(legend.key = element_rect(fill = "darkgoldenrod1"))
base + theme(legend.key = element_rect(fill = NA))        # sin fondo
# (también fill = "transparent")

# ---- 11. Tamaño de los símbolos de la leyenda ----
base +
  theme(legend.key = element_rect(fill = NA)) +
  guides(color = guide_legend(override.aes = list(size = 6)))

# ---- 12. Dejar una capa fuera de la leyenda ----
base + geom_rug()                          # la alfombra también aparece en la leyenda
base + geom_rug(show.legend = FALSE)       # solo los puntos

# ---- 13. Leyenda manual (una línea y un punto) ----
# Se usan los datos de un solo mes para que la línea tenga sentido
julio <- aq |> filter(Month == 7)

# Una cadena dentro de aes() fuerza la leyenda:
ggplot(julio, aes(Day, Ozone)) +
  geom_line(aes(color = "línea")) +
  geom_point(aes(color = "puntos")) +
  labs(x = "Día de julio", y = "Ozono (ppb)") +
  scale_color_discrete("Tipo:")

# Colores a mano con scale_color_manual() y símbolos con override.aes:
ggplot(julio, aes(Day, Ozone)) +
  geom_line(aes(color = "línea")) +
  geom_point(aes(color = "puntos")) +
  labs(x = "Día de julio", y = "Ozono (ppb)") +
  scale_color_manual(name = NULL, guide = "legend",
                     values = c("puntos" = "darkorange2", "línea" = "gray")) +
  guides(color = guide_legend(override.aes = list(linetype = c(1, 0),
                                                  shape = c(NA, 16))))
# ATENCIÓN: el orden de linetype y shape sigue el orden de los niveles de la leyenda
# (alfabético: "línea", "puntos"). Si cambias los nombres, revisa que cada símbolo
# corresponda a su etiqueta.

# ---- 14. Otros estilos: variable continua ----
cont <- ggplot(aq, aes(Fecha, Temp, color = Temp)) +
  geom_point() +
  labs(x = "Fecha", y = "Temperatura (°F)", color = "Temperatura (°F)")
cont                                          # por defecto: guide_colourbar()
cont + guides(color = guide_legend())         # claves discretas para esos cortes

# guide_bins() y guide_coloursteps() están pensadas para escalas BINNED (la
# documentación las describe así). Con una variable continua, primero se discretiza:
cont + scale_color_binned() + guides(color = guide_bins())
cont + scale_color_binned() + guides(color = guide_coloursteps())
