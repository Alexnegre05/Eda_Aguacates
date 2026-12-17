import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns

import os
import sys

# Añade la carpeta raíz (EDA_AGUACATES) a la ruta de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def generar_histograma_prueba(df, eje_x):
    
    figure = plt.figure()  # esto es el recuadro 

    ax = figure.add_subplot(1,1,1) # esto es divie en una fila, 1 columan y pon el eje en el tercer elemento, si pones 1 te pone todo el eje si pones
    # si pones 2 te recorta en la mitad el tamaño de el eje x,y que hayas puesto, de esta manera puedes poner mas de un grafico en la misma pantalla
    # no acepta decimales, el tercer valor permite indicar en que cuadrante va la grafica ejemplo (2,2,3) no modificar mas alla de m*n con m*n los dos primeros valores

    

    # poner nombre a los ejes
    plt.xlabel("Texto eje X")
    plt.ylabel("Texto eje Y")

    # plt.xlim(0, 10) # para que el eje vaya de min a max
    # plt.ylim(-3, 10)

    plt.grid(True) # esto añade una cuadricula si quieres

    sns.lineplot(data=df[eje_x], ax=ax) # esto grafica una linea recta

    # sns.histplot hace lo mismo pero grafica directamente un histograma

    sns.histplot(data=df[eje_x], ax=ax)

    sns.boxplot(data=df, x=eje_x, ax=ax) # para un boxplot

    sns.countplot(data=df[eje_x], ax=ax) # para las barras

    matriz_correlacion = df.corr(numeric_only=True) # esto es para que te de la matriz de correlacion de pearson

    sns.heatmap(data=matriz_correlacion, annot=True, ax=ax) # annot true para que dentrod e cada recuadro se grafique

    plt.show()  # esto lo muestra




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

def histograma_estaciones(dataframe_primavera, dataframe_verano, dataframe_otoño, dataframe_invierno, eje_x, escala_log):
        
    # 1. Creamos la pantalla dividida en 2 filas y 2 columnas
    fig, axes = plt.subplots(2, 2, figsize=(14, 10), sharex=True, sharey=True)

    # Lista con tus 4 DataFrames y sus nombres
    estaciones = [
        (dataframe_primavera, "Primavera"),
        (dataframe_verano, "Verano"),
        (dataframe_otoño, "Otoño"),
        (dataframe_invierno, "Invierno")
    ]

    # 2. Recorremos las 4 estaciones y cada cuadrante (axes.flat convierte la matriz 2x2 en lista de 4)
    for ax, (df_est, nombre) in zip(axes.flat, estaciones):
        # Filtramos las macro-regiones igual que antes
        datos = df_est[~df_est["region"].isin(MACRO_Y_TOTAL)]
        
        if escala_log:

            datos = datos[datos[eje_x] > 0]
        sns.histplot(
            data=datos,
            x=eje_x,
            bins=30,
            kde=True,
            hue="type",
            palette="Set2",
            log_scale=escala_log,
            ax=ax
        )
        
        ax.set_title(f"Distribución en {nombre}", fontsize=12)

        ax.set_xlabel(eje_x)

        ax.set_ylabel("Frecuencia")

        if eje_x == "AveragePrice":

            ax.xaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.2f}"))
        
        else:
            ax.xaxis.set_major_formatter(ticker.StrMethodFormatter("{x:,.0f}"))
    
        
        ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.show()

    # generar_histograma_prueba(dataframe_primavera, "AveragePrice")



