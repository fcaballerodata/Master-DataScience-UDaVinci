# UD06 · Títulos en ggplot2 — Descubrimiento de Conocimiento con Lenguaje R (T4)
#
# AVISO: este código NO se ejecutó en mi entorno de trabajo (R no está disponible).
# Córrelo en RStudio. Usa solo `airquality`, que viene con R (Temp en °F, Ozone en ppb).
# La guía de la unidad usa el dataset `chic`, que no tenemos; el código de la guía es
# una adaptación del tutorial de Scherer (2019).
#
# Paquetes: tidyverse (ggplot2). Para la sección 4: showtext (necesita internet
# para descargar la fuente de Google Fonts).

library(tidyverse)

base <- ggplot(airquality, aes(x = Temp, y = Ozone)) +
  geom_point(color = "firebrick") +
  labs(x = "Temperatura (°F)", y = "Ozono (ppb)")

# ---- 1. Título, subtítulo, pie y etiqueta en un solo labs() ----
con_titulos <- base +
  labs(title    = "El ozono sube con la temperatura",
       subtitle = "Observaciones diarias, mayo a septiembre de 1973",
       caption  = "Datos: airquality (incluido en R)",
       tag      = "Fig. 1")
con_titulos

# Quitar un elemento: NULL
con_titulos + labs(subtitle = NULL, tag = NULL)

# ---- 2. Formato y espacio: theme() + element_text() ----
# margin(t, r, b, l): arriba, derecha, abajo, izquierda ("trouble")
con_titulos +
  theme(plot.title    = element_text(face = "bold", size = 14,
                                     margin = margin(10, 0, 10, 0)),
        plot.subtitle = element_text(color = "gray40"),
        plot.caption  = element_text(face = "italic"))

# ---- 3. Posición ----
# hjust: 0 = izquierda, 0.5 = centro, 1 = derecha
con_titulos + theme(plot.title = element_text(hjust = .5))

# Alinear con TODO el gráfico (no solo con el panel); útil con etiquetas largas
con_titulos +
  theme(plot.title.position   = "plot",
        plot.caption.position = "plot",
        plot.caption          = element_text(hjust = 0))

# ---- 4. Fuente de Google (con showtext) ----
library(showtext)
font_add_google("Playfair Display", "playfair")   # nombre en Google Fonts, alias
showtext_auto()                                   # sin esta línea la fuente suele no aplicarse
con_titulos + theme(plot.title = element_text(family = "playfair", size = 18))
# Para comprobar que quedó registrada:  sysfonts::font_families()

# ---- 5. Título de dos líneas: \n y lineheight ----
base +
  ggtitle("Ozono y temperatura\nen Nueva York, 1973") +
  theme(plot.title = element_text(lineheight = .8, size = 16))   # < 1 = líneas más juntas

# ---- 6. Misma fuente para todos los textos del gráfico (una vez por sesión) ----
theme_set(theme_bw(base_size = 12, base_family = "playfair"))

# ---- 7. Un título que dice la conclusión (ver Viz UD2) ----
base +
  labs(title    = "Los días más calurosos concentran el ozono más alto",
       subtitle = "Ozono (ppb) frente a temperatura (°F), mayo a septiembre de 1973",
       caption  = "Fuente: airquality (R). Faltantes de ozono omitidos.") +
  theme(plot.title.position = "plot")
