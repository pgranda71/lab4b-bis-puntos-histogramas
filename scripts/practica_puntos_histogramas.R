# practica_puntos_histogramas.R - Practica guiada 4b-bis
# Ejecuta desde la raiz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(
    file.path("figuras", paste0(nombre, ".png")),
    p,
    width = width,
    height = height,
    dpi = 150,
    bg = "white"
  )
}

dir.create("figuras", showWarnings = FALSE)

ventas <- read.csv("data/ventas_express.csv",
                   encoding = "UTF-8", stringsAsFactors = FALSE)

cat("=== Forma y estructura ===\n")
str(ventas)
cat("\n=== Primeras filas ===\n")
print(head(ventas))

resumen_tienda <- ventas |>
  group_by(tienda) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

resumen_tipo_dia <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  )

cat("\n=== Resumen por tienda ===\n")
print(resumen_tienda)
cat("\n=== Resumen por tipo de dia ===\n")
print(resumen_tipo_dia)

cat("\n=== Verificacion ===\n")
print(table(ventas$tienda))
print(table(ventas$tipo_dia))
cat("Valores faltantes:", sum(is.na(ventas)), "\n")

stopifnot(nrow(ventas) == 120)
stopifnot(all(table(ventas$tienda) == 30))
stopifnot(table(ventas$tipo_dia)[["Laborable"]] == 80)
stopifnot(table(ventas$tipo_dia)[["Fin de semana"]] == 40)
stopifnot(sum(is.na(ventas)) == 0)

orden_tienda <- resumen_tienda |> pull(tienda)

ventas <- ventas |>
  mutate(
    tienda = factor(tienda, levels = orden_tienda),
    tipo_dia = factor(
      tipo_dia,
      levels = c("Laborable", "Fin de semana")
    )
  )

set.seed(7)
puntos_tienda <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(
    width = 0.16,
    height = 0,
    alpha = 0.65,
    size = 2,
    color = AZUL
  ) +
  stat_summary(
    fun = median,
    fun.min = median,
    fun.max = median,
    geom = "errorbar",
    width = 0.5,
    color = ORO,
    linewidth = 1
  ) +
  labs(
    title = "Ventas diarias por tienda",
    x = "Tienda",
    y = "Ventas diarias (USD)"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()

guardar(puntos_tienda, "puntos_ventas_tienda")

puntos_tipo_dia <- ggplot(
  ventas,
  aes(x = tienda, y = ventas, color = tipo_dia)
) +
  geom_jitter(
    width = 0.16,
    height = 0,
    alpha = 0.65,
    size = 2
  ) +
  scale_color_manual(
    values = c("Laborable" = AZUL, "Fin de semana" = ORO)
  ) +
  labs(
    title = "Ventas diarias por tienda y tipo de dia",
    x = "Tienda",
    y = "Ventas diarias (USD)",
    color = "Tipo de dia"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()

guardar(puntos_tipo_dia, "puntos_ventas_tipo_dia")

limites <- range(ventas$ventas)
media <- mean(ventas$ventas)
mediana <- median(ventas$ventas)

for (b in c(10, 40)) {
  histograma <- ggplot(ventas, aes(x = ventas)) +
    geom_histogram(
      bins = b,
      boundary = limites[1],
      fill = AZUL,
      color = "white"
    ) +
    labs(
      title = paste("Distribucion de ventas diarias:", b, "intervalos"),
      x = "Ventas diarias (USD)",
      y = "Dias"
    ) +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()

  guardar(histograma, paste0("hist_bins", b))
}

histograma_elegido <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(
    bins = 20,
    boundary = limites[1],
    fill = AZUL,
    color = "white"
  ) +
  geom_vline(
    xintercept = media,
    color = ORO,
    linewidth = 1
  ) +
  geom_vline(
    xintercept = mediana,
    color = ORO,
    linewidth = 1,
    linetype = "dashed"
  ) +
  labs(
    title = "Ventas diarias; 20 intervalos elegidos",
    subtitle = paste0(
      "Linea solida: media ", round(media), " USD",
      " | Linea discontinua: mediana ", round(mediana), " USD"
    ),
    x = "Ventas diarias (USD)",
    y = "Dias"
  ) +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()

guardar(histograma_elegido, "hist_bins20")

medianas_tipo_dia <- ventas |>
  group_by(tipo_dia) |>
  summarise(mediana = median(ventas), .groups = "drop")

hist_por_tipo_dia <- ggplot(
  ventas,
  aes(x = ventas, fill = tipo_dia)
) +
  geom_histogram(
    bins = 20,
    boundary = limites[1],
    color = "white"
  ) +
  geom_vline(
    data = medianas_tipo_dia,
    aes(xintercept = mediana),
    color = "black",
    linewidth = 0.8,
    linetype = "dashed"
  ) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  scale_fill_manual(
    values = c("Laborable" = AZUL, "Fin de semana" = ORO),
    guide = "none"
  ) +
  labs(
    title = "Distribucion de ventas por tipo de dia",
    x = "Ventas diarias (USD)",
    y = "Dias"
  ) +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  theme_minimal()

guardar(hist_por_tipo_dia, "hist_por_tipo_dia", width = 9.2, height = 4)

cat("\n=== Conteos por bin ===\n")
for (b in c(10, 20, 40)) {
  conteos <- hist(
    ventas$ventas,
    breaks = b,
    plot = FALSE
  )$counts
  cat(paste0(b, " bins: "), paste(conteos, collapse = ", "), "\n")
}

cat("\n=== Tres valores mas bajos ===\n")
print(
  ventas |>
    arrange(ventas) |>
    slice_head(n = 3) |>
    select(fecha, dia_semana, tienda, tipo_dia, ventas)
)

cat("\n=== Tres valores mas altos ===\n")
print(
  ventas |>
    arrange(desc(ventas)) |>
    slice_head(n = 3) |>
    select(fecha, dia_semana, tienda, tipo_dia, ventas)
)

cat("\n=== Laborable mas alto ===\n")
print(
  ventas |>
    filter(tipo_dia == "Laborable") |>
    arrange(desc(ventas)) |>
    slice_head(n = 1) |>
    select(fecha, dia_semana, tienda, tipo_dia, ventas)
)

graficos <- list.files("figuras", pattern = "\\.png$", full.names = FALSE)
cat("\nSe encontraron", length(graficos), "graficos en figuras/: \n")
print(graficos)
stopifnot(length(graficos) == 6)

cat("\nListo: revisa los graficos en figuras/\n")
