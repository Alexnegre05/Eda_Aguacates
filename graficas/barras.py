from dataframe import generar_dataframe
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns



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


def graficar_barras(df, columna, solo_ciudades=True, año=None):
  """Dibuja un gráfico de barras de frecuencia absoluta (conteo de filas)

    para una variable categórica.
    """
  if columna not in df.columns:
    print(f"Error: La columna '{columna}' no existe en el DataFrame.")
    return

  datos = df.copy()

  # Filtrar regiones agregadas (misma lógica que en tus histogramas)
  if solo_ciudades and "region" in datos.columns:
    datos = datos[~datos["region"].isin(MACRO_Y_TOTAL)]

  # Filtro opcional por año
  if año is not None and "Date" in datos.columns:
    datos["Date"] = pd.to_datetime(datos["Date"])
    datos = datos[datos["Date"].dt.year == año]
    if datos.empty:
      print(f"No hay datos disponibles para el año {año}.")
      return

  fig, ax = plt.subplots(figsize=(8, 5))
  subtitulo = " (Solo 45 ciudades)" if solo_ciudades else " (Todas las regiones)"
  texto_año = f" — Año {año}" if año is not None else ""

  orden = datos[columna].value_counts().index

  sns.countplot(
      data=datos,
      x=columna,
      order=orden,
      hue=columna,
      palette="Set2",
      legend=False,
      ax=ax,
  )

  # Muestra el número exacto encima de cada barra
  for contenedor in ax.containers:
    labels = [f"{v:,.0f}" for v in contenedor.datavalues]
    ax.bar_label(contenedor, labels=labels, padding=4, fontsize=10)

  if len(orden) > 10:
    plt.xticks(rotation=90, fontsize=8)

  ax.yaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.0f}"))
  ax.set_title(
      f"Frecuencia de '{columna}'{texto_año}{subtitulo}", fontsize=13, pad=12
  )
  ax.set_ylabel("Frecuencia (Conteo)")
  ax.set_xlabel(columna)
  ax.grid(axis="y", alpha=0.3)
  ax.margins(y=0.12)
  plt.tight_layout()
  plt.show()


df = generar_dataframe()
# --- EJEMPLO DE USO ---
graficar_barras(df, "type")
