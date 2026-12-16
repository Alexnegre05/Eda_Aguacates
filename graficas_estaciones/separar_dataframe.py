import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns

import os
import sys

# Añade la carpeta raíz (EDA_AGUACATES) a la ruta de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from graficas.histograma import graficar_histograma_general, graficar_histograma_por_año

import os
import sys

# Añade la carpeta raíz (EDA_AGUACATES) a la ruta de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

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
dataframe_primavera = separar_dataframe(2, dataframe)

df_copy = dataframe_primavera.copy()


def generar_histograma_prueba(df):
    
    figure = plt.figure()  # esto es el recuadro 

    ax = figure.add_subplot(1,1,1) # esto es divie en una fila, 1 columan y pon el eje en el tercer elemento, si pones 1 te pone todo el eje si pones
    # si pones 2 te recorta en la mitad el tamaño de el eje x,y que hayas puesto, de esta manera puedes poner mas de un grafico en la misma pantalla
    # no acepta decimales, el tercer valor permite indicar en que cuadrante va la grafica ejemplo (2,2,3) no modificar mas alla de m*n con m*n los dos primeros valores

    plt.show()  # esto lo muestra

    # poner nombre a los ejes
    plt.xlabel("Texto eje X")
    plt.ylabel("Texto eje Y")

    plt.xlim(0, 10) # para que el eje vaya de min a max
    plt.xlim(-3, 10)

    plt.grid(True) # esto añade una cuadricula si quieres


graficar_histograma_general(dataframe_primavera, "AveragePrice", bins=30, escala_log=True, separar_tipo=True)

generar_histograma_prueba(dataframe_primavera)







    
