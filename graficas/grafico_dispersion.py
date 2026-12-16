import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns
import os
import sys

# Añade la carpeta raíz (EDA_AGUACATES) a la ruta de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from dataframe import generar_dataframe


df = generar_dataframe()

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


def graficar_dispersion(
    df,
    col_x,
    col_y,
    solo_ciudades=True,
    separar_tipo=True,
    tipo=None,
    año=None,
    log_x=False,
    log_y=False,
):
  """Dibuja un gráfico de dispersión (scatter plot) entre dos variables numéricas.

    Parámetros:
    - separar_tipo: True para colorear 'conventional' y 'organic' en la misma gráfica.
    - tipo: None (muestra ambos), 'conventional' o 'organic' (filtra solo uno).
    """
  if col_x not in df.columns or col_y not in df.columns:
    print(f"Error: Verifica que '{col_x}' y '{col_y}' existan en el DataFrame.")
    return

  datos = df.copy()

  # 1. Filtrar regiones agregadas
  if solo_ciudades and "region" in datos.columns:
    datos = datos[~datos["region"].isin(MACRO_Y_TOTAL)]

  # 2. Filtrar por un tipo concreto si se indica
  if tipo is not None and "type" in datos.columns:
    datos = datos[datos["type"] == tipo]
    if datos.empty:
      print(f"No hay datos disponibles para el tipo '{tipo}'.")
      return

  # 3. Filtro opcional por año
  if año is not None and "Date" in datos.columns:
    datos["Date"] = pd.to_datetime(datos["Date"])
    datos = datos[datos["Date"].dt.year == año]
    if datos.empty:
      print(f"No hay datos disponibles para el año {año}.")
      return

  # 4. Filtrar > 0 si se activa escala logarítmica en algún eje
  if log_x:
    datos = datos[datos[col_x] > 0]
  if log_y:
    datos = datos[datos[col_y] > 0]

  fig, ax = plt.subplots(figsize=(9, 6))

  # Si filtramos por un solo tipo, le asignamos su color correspondiente de Set2
  if tipo == "conventional":
    hue_col = None
    color_unico = sns.color_palette("Set2")[0]
  elif tipo == "organic":
    hue_col = None
    color_unico = sns.color_palette("Set2")[1]
  else:
    hue_col = "type" if (separar_tipo and "type" in datos.columns) else None
    color_unico = "#2E86AB"

  sns.scatterplot(
      data=datos,
      x=col_x,
      y=col_y,
      hue=hue_col,
      palette="Set2" if hue_col else None,
      color=None if hue_col else color_unico,
      alpha=0.35,
      s=22,
      edgecolor="none",
      ax=ax,
  )

  if log_x:
    ax.set_xscale("log")
  if log_y:
    ax.set_yscale("log")

  fmt_x = "{x:,.2f}" if col_x == "AveragePrice" else "{x:,.0f}"
  fmt_y = "{x:,.2f}" if col_y == "AveragePrice" else "{x:,.0f}"
  ax.xaxis.set_major_formatter(ticker.StrMethodFormatter(fmt_x))
  ax.yaxis.set_major_formatter(ticker.StrMethodFormatter(fmt_y))

  subtitulo = " (Solo 45 ciudades)" if solo_ciudades else " (Todas las regiones)"
  texto_tipo = f" — Tipo: {tipo}" if tipo is not None else ""
  texto_año = f" — Año {año}" if año is not None else ""
  ax.set_title(
      f"Dispersión: '{col_x}' vs '{col_y}'{texto_tipo}{texto_año}{subtitulo}",
      fontsize=13,
      pad=12,
  )
  ax.set_xlabel(col_x)
  ax.set_ylabel(col_y)
  ax.grid(True, which="major", alpha=0.3)
  plt.tight_layout()
  plt.show()




graficar_dispersion(df, "pequeño", "AveragePrice", log_x=True)
