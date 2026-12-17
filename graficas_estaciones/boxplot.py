import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns




# Lista global de regiones agregadas a excluir por defecto
MACRO_Y_TOTAL = [
    "TotalUS",
    "California",
    "GreatLakes",
    "Midsouth",
    "Northeast",
    "Plains",
    "SouthCentral",
    "Southeast",
    "West",
]


def boxplot_estaciones(
    dataframe_primavera,
    dataframe_verano,
    dataframe_otoño,
    dataframe_invierno,
    eje_y,
    escala_log=False,
):
  # 1. Añadimos la etiqueta de cada estación y unimos los 4 DataFrames en uno solo
  df_todas = pd.concat(
      [
          dataframe_primavera.assign(Estacion="Primavera"),
          dataframe_verano.assign(Estacion="Verano"),
          dataframe_otoño.assign(Estacion="Otoño"),
          dataframe_invierno.assign(Estacion="Invierno"),
      ],
      ignore_index=True,
  )

  # 2. Filtramos las macro-regiones para quedarnos solo con las 45 ciudades
  datos = df_todas[~df_todas["region"].isin(MACRO_Y_TOTAL)]

  # 3. Si activas escala_log, quitamos los ceros para evitar errores matemáticos
  if escala_log:
    datos = datos[datos[eje_y] > 0]

  # 4. Creamos el lienzo y dibujamos el boxplot
  fig, ax = plt.subplots(figsize=(10, 5))

  sns.boxplot(
      data=datos,
      x="Estacion",
      y=eje_y,
      hue="type",
      palette="Set2",
      ax=ax,
  )

  # 5. Aplicamos escala logarítmica en el eje Y si se solicita
  if escala_log:
    ax.set_yscale("log")

  # 6. Personalizamos títulos, etiquetas y formato numérico
  ax.set_title(f"Comparación de '{eje_y}' por estación (Solo 45 ciudades)", fontsize=12)
  ax.set_xlabel("Estación")
  ax.set_ylabel(eje_y)

  if eje_y == "AveragePrice":
    ax.yaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.2f}"))
  else:
    ax.yaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.0f}"))

  ax.grid(axis="y", alpha=0.3)
  plt.tight_layout()
  plt.show()