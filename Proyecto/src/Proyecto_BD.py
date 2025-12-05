import mysql.connector
from sqlalchemy import create_engine
from configuracion.Proyecto_configuracion import host, user, password, port, database

def get_connection(): #Hacerlo funcion para ser más rapido, retorna una conexion
    return mysql.connector.connect(
        #Se usa los valores guardado en el entorno virtual conectado ante el archivo Proyecto_configuracion
        host=host,
        user=user,
        password=password,
        port=port,
        database=database
    )

def get_connection_engine(user, host, password, port, database):
    return create_engine(f"mysql+mysqlconnector://{user}:{password}@{host}:{port}/{database}"
)
def get_engine():
    engine = get_connection_engine(user, host, password, port, database)
    return engine

def get_cursor(conexion):
    return conexion.cursor()


#class Estructura_BD:
    #def __init__(self, Nombre_Tabla)

    
def DDL(Nombre_Tabla, Lista_Nombre_Columnas, Lista_Tipo_atributo, PK, Diccionario_FK, cursor): #FK formato = {Tabla_relacionada: [Lista_Columna_relacionada]}
    Lista_Columnas = []
    for i in range(len(Lista_Nombre_Columnas)):
        Lista_Columnas.append(str(Lista_Nombre_Columnas[i]) + str(Lista_Tipo_atributo[i]))
    cursor.execute(f"DROP TABLE IF EXISTS {Nombre_Tabla}")    
    Sentencia_DDL =  f"CREATE TABLE {Nombre_Tabla} (" + ",".join(Lista_Columnas) #El , parte desde el segundo valor de la lista
    #Tres if para tomar un caso determinado
    
    if PK == None and Diccionario_FK == None:
        Sentencia_DDL += ")"
        
    if PK != None: #Primero
        Sentencia_DDL += f", PRIMARY KEY ({PK})"
        if Diccionario_FK == None:
            Sentencia_DDL += ")"

    if Diccionario_FK != None: #Segundo
        for i in Diccionario_FK: #Nombre_llave = Tabla_relacionada, Contenido_llave = Columna_relacionada
            Nombre_llave = Diccionario_FK[i]
            for Contenido_llave in Nombre_llave:
                Sentencia_DDL += f", FOREIGN KEY ({Contenido_llave}) REFERENCES {Nombre_llave} ({Contenido_llave}) ON DELETE CASCADE ON UPDATE CASCADE"
        Sentencia_DDL += ")"
    return cursor.execute(Sentencia_DDL)

        
def DML(Nombre_Tabla, Lista_Nombre_Columnas, Lista_Filas, cursor): #Lista_Filas formato = [Instancias]
    Sentencia_DML = f"INSERT INTO {Nombre_Tabla} (" + ",".join(Lista_Nombre_Columnas) + ") VALUES \n" + "(" + ",".join(["%s"] * len(Lista_Nombre_Columnas)) + ")"
    Limite = 0
    Fila = []
    Lista_Tupla_Fila = []
    for i in Lista_Filas:
        Limite += 1
        Fila.append(i)
        if Limite == len(Lista_Nombre_Columnas):
            Lista_Tupla_Fila.append(tuple(Fila))
            Fila = []
            Limite = 0
    #print(Lista_Tupla_Fila)
    return cursor.executemany(Sentencia_DML, Lista_Tupla_Fila)
        
        
    
    
