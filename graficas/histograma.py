from dataframe import generar_dataframe
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns

import os
import sys

# Añade la carpeta raíz (EDA_AGUACATES) a la ruta de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

df = generar_dataframe()

# Aseguramos formato fecha desde el principio
if "Date" in df.columns:
  df["Date"] = pd.to_datetime(df["Date"])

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


def _dibujar_distribucion(
    datos,
    columna,
    titulo,
    bins="auto",
    color="#2E86AB",
    escala_log=False,
    separar_tipo=False,
):
  """Función auxiliar interna para evitar repetir el código de dibujo."""
  serie = datos[columna].dropna()
  fig, ax = plt.subplots(figsize=(10, 5))

  hue_col = (
      "type" if (separar_tipo and "type" in datos.columns) else None
  )

  if pd.api.types.is_numeric_dtype(serie):
    datos_plot = datos.copy()

    if escala_log:
      # Filtramos > 0 para evitar errores matemáticos con log(0)
      ceros = (datos_plot[columna] <= 0).sum()
      datos_plot = datos_plot[datos_plot[columna] > 0]
      if ceros > 0:
        titulo += f"\n(Escala logarítmica — {ceros} registros en 0 omitidos)"
      else:
        titulo += " (Escala logarítmica)"

    sns.histplot(
        data=datos_plot,
        x=columna,
        bins=bins,
        kde=True,
        hue=hue_col,
        color=None if hue_col else color,
        palette="Set2" if hue_col else None,
        log_scale=escala_log,
        ax=ax,
    )
    ax.set_ylabel("Frecuencia (Conteo)")

    # Formato de números legible sin notación científica (1e6)
    if columna == "AveragePrice":
      ax.xaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.2f}"))
    else:
      ax.xaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.0f}"))

  elif pd.api.types.is_datetime64_any_dtype(serie):
    sns.histplot(
        data=datos,
        x=columna,
        bins=bins,
        hue=hue_col,
        color=None if hue_col else color,
        palette="Set2" if hue_col else None,
        ax=ax,
    )
    plt.xticks(rotation=45)
    ax.set_ylabel("Frecuencia (Registros por tramo)")

  else:
    orden = serie.value_counts().index
    sns.countplot(
        data=datos,
        x=columna,
        order=orden,
        hue=hue_col,
        color=None if hue_col else color,
        palette="Set2" if hue_col else None,
        ax=ax,
    )
    if len(orden) > 10:
      plt.xticks(rotation=90, fontsize=8)
    else:
      plt.xticks(rotation=45)
    ax.set_ylabel("Frecuencia absoluta")

  ax.set_title(titulo, fontsize=13, pad=12)
  ax.set_xlabel(f"{columna}" if pd.api.types.is_numeric_dtype(serie) and columna != "AveragePrice" else columna)
  ax.grid(axis="y", alpha=0.3)
  plt.tight_layout()
  plt.show()


# -------------------------------------------------------------------
# FUNCIÓN 1: Histograma general (todos los años juntos)
# -------------------------------------------------------------------
def graficar_histograma_general(
    df,
    columna,
    solo_ciudades=True,
    bins="auto",
    color="#2E86AB",
    escala_log=False,
    separar_tipo=False,
):
  if columna not in df.columns:
    print(f"Error: La columna '{columna}' no existe en el DataFrame.")
    return

  datos = df.copy()
  if solo_ciudades and "region" in datos.columns:
    datos = datos[~datos["region"].isin(MACRO_Y_TOTAL)]

  subtitulo = " (Solo 45 ciudades)" if solo_ciudades else " (Todas las regiones)"
  titulo = f"Distribución general de '{columna}'{subtitulo}"
  _dibujar_distribucion(
      datos,
      columna,
      titulo,
      bins=bins,
      color=color,
      escala_log=escala_log,
      separar_tipo=separar_tipo,
  )


# -------------------------------------------------------------------
# FUNCIÓN 2: Histograma filtrado por un año concreto
# -------------------------------------------------------------------
def graficar_histograma_por_año(
    df,
    columna,
    año,
    solo_ciudades=True,
    bins="auto",
    color="#2E86AB",
    escala_log=False,
    separar_tipo=False,
):
  if columna not in df.columns:
    print(f"Error: La columna '{columna}' no existe en el DataFrame.")
    return

  datos = df.copy()
  if solo_ciudades and "region" in datos.columns:
    datos = datos[~datos["region"].isin(MACRO_Y_TOTAL)]

  if "Date" not in datos.columns:
    print("Error: No se encuentra la columna 'Date' para filtrar por año.")
    return

  datos = datos[datos["Date"].dt.year == año]

  if datos.empty:
    print(f"No hay datos disponibles para el año {año}.")
    return

  subtitulo = " (Solo 45 ciudades)" if solo_ciudades else " (Todas las regiones)"
  titulo = f"Distribución de '{columna}' — Año {año}{subtitulo}"
  _dibujar_distribucion(
      datos,
      columna,
      titulo,
      bins=bins,
      color=color,
      escala_log=escala_log,
      separar_tipo=separar_tipo,
  )


# # --- EJEMPLOS DE USO ---
# # 1. Para volúmenes (usa escala_log=True y separar_tipo=True para ver la distribución real):
# graficar_histograma_general(
#     df, "pequeño", bins=30, escala_log=True, separar_tipo=True
# )