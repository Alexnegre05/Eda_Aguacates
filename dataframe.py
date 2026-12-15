import pandas as pd


def generar_dataframe():
    
    # Cargar el archivo CSV generando un índice automático nuevo
    df = pd.read_csv("avocado.csv")

    df_original = df.copy() # nos creamos una copia 

    print("Los datos se muestran como una matriz m,n de tamaño (",df_original.shape[0],",",df_original.shape[1],")")

    print("total de datos: ", df_original.shape[0]*df_original.shape[1])

    print("informacion de el dataframe: ", df_original.info())


    print("ver datos originales")
    print(df_original.head(100))


    coinciden = 0
    no_coinciden = 0

    # Recorrer fila por fila el DataFrame

    # miramos si la columna año y date son lo mismo es decir si el año se repite

    for indice, fila in df_original.iterrows():

        # Tomar los primeros 4 caracteres de Date ("2015") y convertirlos a entero
        anio_date = int(str(fila["Date"])[:4])

        anio_col = int(fila["year"])
        
        if anio_date == anio_col:

            coinciden = coinciden + 1
        else:
            no_coinciden = no_coinciden + 1
            # print(f"Error en la fila {indice}: Date es {fila['Date']} pero year es {anio_col}")

    print(f"Total de filas revisadas: {coinciden + no_coinciden}")

    print(f"Filas donde el año coincide: {coinciden}")

    print(f"Filas donde el año NO coincide: {no_coinciden}")



    df = df.drop(columns=["year"])

    print(df.head())



    fechas = pd.to_datetime(df_original["Date"])

    van_de_7_en_7 = 0
    no_van_de_7_en_7 = 0
    reseteos_de_grupo = 0

    # Recorrer desde la segunda fila (índice 1) hasta el final
    for i in range(1, len(df_original)):

        misma_region = df_original["region"].iloc[i] == df_original["region"].iloc[i - 1]

        mismo_tipo = df_original["type"].iloc[i] == df_original["type"].iloc[i - 1]
        
        # Solo comparamos los 7 días si seguimos en la misma región y tipo
        if misma_region and mismo_tipo:

            diferencia_dias = abs((fechas.iloc[i] - fechas.iloc[i - 1]).days)
            
            if diferencia_dias == 7:

                van_de_7_en_7 =van_de_7_en_7 + 1
            else:

                no_van_de_7_en_7 =no_van_de_7_en_7 + 1

                # print(f"Fallo en fila {i}: {df_original['region'].iloc[i]} ({df_original['type'].iloc[i]}) saltó {diferencia_dias} días")
        else:
            reseteos_de_grupo =reseteos_de_grupo + 1

    print(f"Saltos de exactamente 7 días: {van_de_7_en_7}")
    print(f"Saltos diferentes a 7 días (fallos reales): {no_van_de_7_en_7}")
    print(f"Reseteos por cambio de región/tipo: {reseteos_de_grupo}")




    suben_de_1_en_1 = 0

    no_suben_de_1_en_1 = 0

    reseteos_a_cero = 0

    reseteos_mal = 0

    for i in range(1, len(df_original)):

        misma_region = df_original["region"].iloc[i] == df_original["region"].iloc[i - 1]

        mismo_tipo = df_original["type"].iloc[i] == df_original["type"].iloc[i - 1]

        mismo_anio = df_original["year"].iloc[i] == df_original["year"].iloc[i - 1]
        
        val_actual = df_original["Unnamed: 0"].iloc[i]

        val_anterior = df_original["Unnamed: 0"].iloc[i - 1]
        
        # Si seguimos en el mismo grupo (región, tipo y año), debería sumar +1
        if misma_region and mismo_tipo and mismo_anio:

            if val_actual - val_anterior == 1:

                suben_de_1_en_1 =suben_de_1_en_1 +  1
            else:
                no_suben_de_1_en_1 =no_suben_de_1_en_1 + 1

        # Si cambia de región, tipo o año, debería resetearse a 0
        else:
            if val_actual == 0:
                reseteos_a_cero =reseteos_a_cero + 1
            else:
                reseteos_mal =reseteos_mal + 1

    print(f"Suben de 1 en 1 dentro del mismo año/región/tipo: {suben_de_1_en_1}")
    print(f"Saltos distintos de 1: {no_suben_de_1_en_1}")
    print(f"Reseteos correctos a 0: {reseteos_a_cero}")
    print(f"Reseteos que NO empiezan en 0: {reseteos_mal}")


    fechas = pd.to_datetime(df_original["Date"])
    coincide_calendario = 0
    no_coincide_calendario = 0

    for i in range(len(df_original)):
        # Semana real del año (de 1 a 52)
        semana_real = fechas.iloc[i].isocalendar().week
        # Si asumimos un año estándar de 52 semanas invertido (52 - semana_real)
        semana_invertida = 52 - semana_real
        
        if df_original["Unnamed: 0"].iloc[i] == semana_invertida:
            coincide_calendario += 1
        else:
            no_coincide_calendario += 1

    print(f"Coincide con la semana invertida de un año completo: {coincide_calendario}")
    print(f"NO coincide (por 2018 incompleto o semanas faltantes): {no_coincide_calendario}")




    max_por_anio = {}

    for i in range(len(df_original)):
        anio = df_original["year"].iloc[i]
        valor_unnamed = df_original["Unnamed: 0"].iloc[i]
        
        # Guardamos el número más alto de Unnamed: 0 encontrado para cada año
        if anio not in max_por_anio or valor_unnamed > max_por_anio[anio]:
            max_por_anio[anio] = valor_unnamed

    for anio, maximo in sorted(max_por_anio.items()):
        # Como empieza en 0, el total de semanas es maximo + 1
        pass
        # print(f"Año {anio}: Unnamed: 0 llega hasta {maximo} -> Total: {maximo + 1} semanas")


    df = df.drop(columns=["Unnamed: 0"])
    print(df.head())



    coinciden_exacto = 0
    coinciden_redondeo = 0
    no_coinciden = 0

    for i in range(len(df_original)):
        total = df_original["Total Bags"].iloc[i]
        suma_bolsas = (
            df_original["Small Bags"].iloc[i]
            + df_original["Large Bags"].iloc[i]
            + df_original["XLarge Bags"].iloc[i]
        )
        
        # 1. Comprobación exacta
        if total == suma_bolsas:
            coinciden_exacto += 1
        # 2. Comprobación con margen de error por decimales flotantes (ej. 0.01)
        elif abs(total - suma_bolsas) < 0.01:
            coinciden_redondeo += 1
        # 3. Diferencia real
        else:
            no_coinciden += 1
            # print(f"Fallo en fila {i}: Total Bags={total} vs Suma={suma_bolsas}")

    # print(f"Total de filas revisadas: {coinciden_exacto + coinciden_redondeo + no_coinciden}")
    # print(f"Coinciden exactamente: {coinciden_exacto}")
    # print(f"Coinciden (con margen de redondeo decimal): {coinciden_redondeo}")
    # print(f"NO coinciden (errores reales): {no_coinciden}")


    df = df.drop(columns=["Total Bags"])

    print(df.head())


    coinciden_exacto = 0
    coinciden_redondeo = 0
    no_coinciden = 0

    for i in range(len(df_original)):
        total_vol = df_original["Total Volume"].iloc[i]
        
        suma_componentes = (
            df_original["pequeño"].iloc[i]
            + df_original["grande"].iloc[i]
            + df_original["extragrande"].iloc[i]
            + df_original["Small Bags"].iloc[i]
            + df_original["Large Bags"].iloc[i]
            + df_original["XLarge Bags"].iloc[i]
        )
        
        # 1. Comprobación exacta
        if total_vol == suma_componentes:
            coinciden_exacto += 1
        # 2. Margen por decimales flotantes o el redondeo de ±1 unidad
        elif abs(total_vol - suma_componentes) <= 1.01:
            coinciden_redondeo += 1
        # 3. Diferencia real mayor a 1 unidad
        else:
            no_coinciden += 1
            # print(f"Fallo en fila {i}: Total Volume={total_vol} vs Suma={suma_componentes}")

    # print(f"Total de filas revisadas: {coinciden_exacto + coinciden_redondeo + no_coinciden}")
    # print(f"Coinciden exactamente: {coinciden_exacto}")
    # print(f"Coinciden (con margen de redondeo <= 1.01): {coinciden_redondeo}")
    # print(f"NO coinciden (diferencia > 1.01): {no_coinciden}")

    suma_df = (
      df["pequeño"]
      + df["grande"]
      + df["extragrande"]
      + df["Small Bags"]
      + df["Large Bags"]
      + df["XLarge Bags"]
    )

    
    df = df[abs(df["Total Volume"] - suma_df) <= 1.01].reset_index(drop=True)
    print(f"Filas restantes tras eliminar las 186 inconsistentes: {len(df)}")

    df = df.drop(columns=["Total Volume"])

    print(df.head())


    # conteo_tipos = {}
    # regiones_por_tipo = {}

    # for i in range(len(df)):
    #     tipo = df["type"].iloc[i]
    #     region = df["region"].iloc[i]
        
    #     # 1. Contar cuántas filas hay de cada tipo
    #     if tipo not in conteo_tipos:
    #         conteo_tipos[tipo] = 0
    #         regiones_por_tipo[tipo] = set() # Usamos un set para guardar regiones sin repetir
            
    #     conteo_tipos[tipo] += 1
    #     regiones_por_tipo[tipo].add(region)

    # # Mostrar resultados
    # print("Tipos encontrados y número de filas:")
    # for tipo, cantidad in conteo_tipos.items():
    #     print(f"- {tipo}: {cantidad} filas")

    # print("\nCantidad de regiones por cada tipo:")
    # for tipo, lista_regiones in regiones_por_tipo.items():
    #     print(f"- {tipo}: {len(lista_regiones)} regiones distintas")
    #     print("  Nombres:", sorted(lista_regiones))


    # conteo_regiones = {}

    # # Contar cuántas filas tiene cada región
    # for i in range(len(df)):
    #     reg = df["region"].iloc[i]
    #     if reg not in conteo_regiones:
    #         conteo_regiones[reg] = 0
    #     conteo_regiones[reg] += 1

    # print(f"Total de regiones únicas: {len(conteo_regiones)}\n")

    # # Imprimir numeradas del 1 al 54 ordenadas alfabéticamente
    # for numero, (reg, cantidad) in enumerate(sorted(conteo_regiones.items()), start=1):
    #     print(f"{numero:2d}. {reg:<25} -> {cantidad} filas")

    return df