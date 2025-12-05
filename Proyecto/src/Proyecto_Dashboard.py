import pandas as pd
import matplotlib.pyplot as plt


def get_archivo_plano(Lista_diccionario):
    return pd.DataFrame(Lista_diccionario)

def get_excel(df, Nombre_archivo, Carpeta):
    return df.to_excel((Carpeta + "/" + Nombre_archivo), index = False)

def get_csv(df, Nombre_archivo):
    return df.to_csv(Nombre_archivo, index = False)

def get_grafico(df, Lista_x, Lista_y, Nombre_x, Nombre_y, Nombre):
    plt.plot(df[Lista_x], df[Lista_y])
    plt.xlabel(Nombre_x)
    plt.ylabel(Nombre_y)
    plt.title(Nombre)
    plt.show()

def datetime(df, Columna):
    return pd.to_datetime(df[Columna])

def lectura_sql(Sentencia, conexion):
    return pd.read_sql(Sentencia, conexion)
    
