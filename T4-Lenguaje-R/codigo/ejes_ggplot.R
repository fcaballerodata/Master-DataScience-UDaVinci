# UD05 · Ejes en ggplot2 — Lenguaje R (T4)
#
# AVISO: este script NO se ejecutó al prepararlo (R no está disponible en mi
# entorno de trabajo). Córrelo en RStudio. Usa solo datasets incluidos en R
# (airquality), así que no necesita archivos externos.
#
# Idea: los ejes se ajustan con labs() (títulos), theme() (estética),
# scale_/coord_ (límites y zoom) y expand_limits() (origen).

library(tidyverse)

base <- ggplot(airquality, aes(x = Temp, y = Ozone)) +
  geom_point(color = "firebrick")

# 1. Títulos con unidades
base + labs(x = "Temperatura (°F)", y = "Ozono (ppb)")

# 2. Espacio entre el título y los números + estética
#    margin(t, r, b, l) = arriba, derecha, abajo, izquierda
base +
  labs(x = "Temperatura (°F)", y = "Ozono (ppb)") +
  theme(axis.title.x = element_text(margin = margin(t = 10), size = 14),
        axis.title.y = element_text(margin = margin(r = 10), size = 14, face = "bold"))

# 3. Rotar etiquetas largas (vjust: 0 = abajo, 1 = arriba)
base + theme(axis.text.x = element_text(angle = 50, hjust = 1, vjust = 1))

# 4. Quitar texto y marcas de un eje; quitar un título
base + theme(axis.text.y = element_blank(), axis.ticks.y = element_blank())
base + labs(x = NULL)          # NULL quita el título Y su espacio; "" deja el espacio

# 5. LIMITAR el eje: ELIMINA datos vs solo ACERCA la vista
base + ylim(c(0, 50))                    # quita puntos; avisa "Removed ... rows" en consola
base + coord_cartesian(ylim = c(0, 50))  # zoom: los datos no cambian

# 5b. Con un boxplot se ve el efecto en la mediana
ggplot(airquality, aes(x = factor(Month), y = Ozone)) + geom_boxplot() + ylim(c(0, 50))
ggplot(airquality, aes(x = factor(Month), y = Ozone)) + geom_boxplot() + coord_cartesian(ylim = c(0, 50))

# 6. Forzar el origen
base + expand_limits(x = 0, y = 0)
base + coord_cartesian(xlim = c(0, NA))  # si el límite ya venía fijado

# 7. Misma escala en ambos ejes (una unidad de x mide lo mismo que una de y)
ggplot(airquality, aes(Temp, Temp + rnorm(nrow(airquality), sd = 5))) +
  geom_point() + coord_fixed()

# 8. Formatear las etiquetas con una función (sin tocar los datos)
base + scale_y_continuous(labels = function(x) paste(x, "ppb"))

# 9. Barras: el eje debe partir de cero
resumen <- airquality |> group_by(Month) |> summarise(ozono = mean(Ozone, na.rm = TRUE))
ggplot(resumen, aes(factor(Month), ozono)) + geom_col() +
  labs(x = "Mes", y = "Ozono medio (ppb)")      # barras: eje desde 0 (por defecto)
