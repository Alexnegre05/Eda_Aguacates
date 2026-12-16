import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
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

def graficar_mapa_calor(
    df, solo_ciudades=True, tipo=None, año=None, metodo="pearson"
):
  """Dibuja un mapa de calor (heatmap) con la matriz de correlación

    de las variables numéricas del DataFrame.

    Parámetros:
    - solo_ciudades: True para excluir regiones agregadas (MACRO_Y_TOTAL).
    - tipo: None (todos), 'conventional' o 'organic'.
    - año: None (todos) o un año concreto (ej. 2017).
    - metodo: 'pearson' (relación lineal) o 'spearman' (relación monótona/rangos).
    """
  datos = df.copy()

  # 1. Filtrar regiones agregadas
  if solo_ciudades and "region" in datos.columns:
    datos = datos[~datos["region"].isin(MACRO_Y_TOTAL)]

  # 2. Filtrar por tipo si se especifica
  if tipo is not None and "type" in datos.columns:
    datos = datos[datos["type"] == tipo]
    if datos.empty:
      print(f"No hay datos disponibles para el tipo '{tipo}'.")
      return

  # 3. Filtrar por año si se especifica
  if año is not None and "Date" in datos.columns:
    datos["Date"] = pd.to_datetime(datos["Date"])
    datos = datos[datos["Date"].dt.year == año]
    if datos.empty:
      print(f"No hay datos disponibles para el año {año}.")
      return

  # Seleccionar solo columnas numéricas
  datos_num = datos.select_dtypes(include=[np.number])

  if datos_num.shape[1] < 2:
    print("No hay suficientes columnas numéricas para calcular correlaciones.")
    return

  # Calcular matriz de correlación
  corr = datos_num.corr(method=metodo)

  # Construir título dinámico
  subtitulo = " (Solo 45 ciudades)" if solo_ciudades else " (Todas las regiones)"
  texto_tipo = f" — Tipo: {tipo}" if tipo is not None else ""
  texto_año = f" — Año {año}" if año is not None else ""
  titulo = f"Mapa de calor de correlaciones ({metodo.capitalize()}){texto_tipo}{texto_año}{subtitulo}"

  # Dibujar heatmap
  fig, ax = plt.subplots(figsize=(9, 7))
  sns.heatmap(
      corr,
      annot=True,  # Muestra el valor numérico en cada celda
      fmt=".2f",  # 2 decimales
      cmap="coolwarm",  # Azul (negativa), blanco (0), rojo (positiva)
      vmin=-1,
      vmax=1,  # Escala fija de -1 a 1 para comparar justamente
      center=0,
      square=True,  # Celdas cuadradas
      linewidths=0.5,
      cbar_kws={"shrink": 0.8, "label": "Coeficiente de correlación"},
      ax=ax,
  )

  ax.set_title(titulo, fontsize=13, pad=14)
  plt.xticks(rotation=45, ha="right")
  plt.yticks(rotation=0)
  plt.tight_layout()
  plt.show()


# --- EJEMPLOS DE USO ---
# 1. Mapa de calor general (todas las variables numéricas, solo 45 ciudades)
graficar_mapa_calor(df)

# 2. Opcional: Separado por tipo (muy revelador para ver cómo cambia la relación con el precio)
# graficar_mapa_calor(df, tipo="conventional")
# graficar_mapa_calor(df, tipo="organic")