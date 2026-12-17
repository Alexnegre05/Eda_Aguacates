import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns

import os
import sys

# Añade la carpeta raíz (EDA_AGUACATES) a la ruta de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from graficas_estaciones.histograma import histograma_estaciones

from dataframe import generar_dataframe

def separar_dataframe(numero, dataframe):

    dataframe_estacion = None

    while(numero < 1 or numero > 4):

        numero = int(input("introduce un numero"))

    filas_filtradas = []

    for i in range(0, len(dataframe)):

        fecha = dataframe["Date"].iloc[i]  # sacamos el date

        # la fecha es formato año-mes-dia 

        mes = int(fecha[5:7])
        dia = int(fecha[8:10])
        mes_dia = mes * 100 + dia  # Ej: 21 de marzo -> 321, 20 de junio -> 620

        
        
        if (321 <= mes_dia <= 620 and numero == 1):

            filas_filtradas.append(dataframe.iloc[i])

        elif (621 <= mes_dia <= 920 and numero == 2):

            filas_filtradas.append(dataframe.iloc[i])

        elif (921 <= mes_dia <= 1220 and numero == 3):

            filas_filtradas.append(dataframe.iloc[i])

        elif (mes_dia >= 1221 or mes_dia <= 320 and numero == 4):

            filas_filtradas.append(dataframe.iloc[i])

    dataframe_estacion = pd.DataFrame(filas_filtradas).reset_index(drop=True)
    
    return dataframe_estacion


dataframe = generar_dataframe()


dataframe["Total aguacates"] = (
    dataframe["pequeño"] + dataframe["grande"] + dataframe["extragrande"]
)

dataframe_primavera = separar_dataframe(1, dataframe)

dataframe_verano = separar_dataframe(2, dataframe)

dataframe_otoño = separar_dataframe(3, dataframe)

dataframe_invierno = separar_dataframe(4, dataframe)



histograma_estaciones(dataframe_primavera, dataframe_verano, dataframe_otoño, dataframe_invierno, "Total aguacates", True)



    
