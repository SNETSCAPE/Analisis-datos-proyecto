from configuracion.Proyecto_configuracion import host, user #Extraer de la carpeta configuracion, el archivo configuracion.py y su contenido
import src.Proyecto_Api
import src.Proyecto_Etl
import src.Proyecto_BD
import src.Proyecto_Dashboard

print("Host: ", host)
print("User: ", user)

#Conectar a la base de datos
conexion = src.Proyecto_BD.get_connection()
cursor = src.Proyecto_BD.get_cursor(conexion)

engine = src.Proyecto_BD.get_engine()

respuesta_1 = src.Proyecto_Api.get_request("https://datos.gob.cl/api/3/action/datastore_search?resource_id=7f8f1255-a13b-4233-aad0-631054a8a025", "1")

#print(respuesta_1)
#Primera api
Columnas_1 = src.Proyecto_Etl.Lista_Nombre_Columnas(respuesta_1)
#print(Columnas_1)
Tipo_Valor_1 = src.Proyecto_Etl.Lista_Tipo_atributo(respuesta_1)
#print(Tipo_Valor_1)
Columnas_PK_1 = src.Proyecto_Etl.identificador_PK(respuesta_1) #Ver arreglo
#print(Columnas_PK_1)
Filas_1 = src.Proyecto_Etl.Lista_Filas(respuesta_1)
#print(Filas_1)
Columnas_1 = src.Proyecto_Etl.seguridad_DDL(Columnas_1)  #Poner seguridad a las sentencias
#Filas_1 = src.Proyecto_Etl.none(respuesta_1) #Corregir valores nulos
#print(Filas_1)
#Crear base de datos con la columna_1
src.Proyecto_BD.DDL("Precios_Productos", Columnas_1, Tipo_Valor_1, "_id", None, cursor)
src.Proyecto_BD.DML("Precios_Productos", Columnas_1, Filas_1, cursor)
conexion.commit()
#cursor.close()
#conexion.close()

print("Base de datos de primera api, creada \n")

respuesta_2 = src.Proyecto_Api.get_request("https://mindicador.cl/api/uf", "2")

Columnas_2 = src.Proyecto_Etl.Lista_Nombre_Columnas_2Api(respuesta_2)
Tipo_Valor_2 = src.Proyecto_Etl.Lista_Tipo_atributo_2Api(respuesta_2, "U")
#Columnas_PK_2 = src.Proyecto_Etl.identificador_PK(respuesta_2), ya que no tiene pk, hay que generarle una
Filas_2 = src.Proyecto_Etl.Lista_Filas_2Api(respuesta_2, "U")
Columnas_2 = src.Proyecto_Etl.seguridad_DDL(Columnas_2)

#Crear Base de datos con la columna_2
#print(Columnas_2)
#print (Tipo_Valor_2)
#print (Filas_2)

src.Proyecto_BD.DDL("uf", Columnas_2, Tipo_Valor_2, "Id", None, cursor)
src.Proyecto_BD.DML("uf", Columnas_2, Filas_2, cursor)

print("Base de datos de la segunda api, creada \n")

respuesta_3 = src.Proyecto_Api.get_request("https://mindicador.cl/api/dolar", "3")

Columnas_3 = src.Proyecto_Etl.Lista_Nombre_Columnas_2Api(respuesta_3)
Tipo_Valor_3 = src.Proyecto_Etl.Lista_Tipo_atributo_2Api(respuesta_3, "D")
Filas_3 = src.Proyecto_Etl.Lista_Filas_2Api(respuesta_3, "D")
Columnas_3 = src.Proyecto_Etl.seguridad_DDL(Columnas_3)

#Crear Base de datos con la columna_3

src.Proyecto_BD.DDL("dolar", Columnas_3, Tipo_Valor_3, "Id", None, cursor)
src.Proyecto_BD.DML("dolar", Columnas_3, Filas_3, cursor)

print("Base de datos de la tercera api, creada \n")

respuesta_4 = src.Proyecto_Api.get_request("https://mindicador.cl/api/euro", "4")

Columnas_4 = src.Proyecto_Etl.Lista_Nombre_Columnas_2Api(respuesta_4)
Tipo_Valor_4 = src.Proyecto_Etl.Lista_Tipo_atributo_2Api(respuesta_4, "E")
Filas_4 = src.Proyecto_Etl.Lista_Filas_2Api(respuesta_4, "E")
Columnas_4 = src.Proyecto_Etl.seguridad_DDL(Columnas_4)

#Crear Base de datos con la columna_4

src.Proyecto_BD.DDL("euro", Columnas_4, Tipo_Valor_4, "Id", None, cursor)
src.Proyecto_BD.DML("euro", Columnas_4, Filas_4, cursor)

print("Base de datos de la cuarta api, creada \n")

respuesta_5 = src.Proyecto_Api.get_request("https://mindicador.cl/api/utm", "5")

Columnas_5 = src.Proyecto_Etl.Lista_Nombre_Columnas_2Api(respuesta_5)
Tipo_Valor_5 = src.Proyecto_Etl.Lista_Tipo_atributo_2Api(respuesta_5, "UT")
Filas_5 = src.Proyecto_Etl.Lista_Filas_2Api(respuesta_5, "UT")
Columnas_5 = src.Proyecto_Etl.seguridad_DDL(Columnas_5)

#Crear Base de datos con la columna_5

src.Proyecto_BD.DDL("utm", Columnas_4, Tipo_Valor_4, "Id", None, cursor)
src.Proyecto_BD.DML("utm", Columnas_4, Filas_4, cursor)

print("Base de datos de la quinta api, creada \n")
print("")

#Para sacar dataframe de las api´s
Diccionario_1 = src.Proyecto_Etl.Lista_Diccionario(respuesta_1, 0, None)
#print(Diccionario_1)
Dataframe_1 = src.Proyecto_Dashboard.get_archivo_plano(Diccionario_1)
src.Proyecto_Dashboard.get_excel(Dataframe_1, "Precios_Productos.xlsx", "excel/auto")
print("Transformación a excel, primera api \n")


Diccionario_2 = src.Proyecto_Etl.Lista_Diccionario(respuesta_2, 1, "U")
Dataframe_2 = src.Proyecto_Dashboard.get_archivo_plano(Diccionario_2)
src.Proyecto_Dashboard.get_excel(Dataframe_2, "Uf.xlsx", "excel/auto")
print("Transformación a excel, segunda api \n")


Diccionario_3 = src.Proyecto_Etl.Lista_Diccionario(respuesta_3, 1, "D")
Dataframe_3 = src.Proyecto_Dashboard.get_archivo_plano(Diccionario_3)
src.Proyecto_Dashboard.get_excel(Dataframe_3, "Dolar.xlsx", "excel/auto")
print("Transformación a excel, tercera api \n")


Diccionario_4 = src.Proyecto_Etl.Lista_Diccionario(respuesta_4, 1, "E")
Dataframe_4 = src.Proyecto_Dashboard.get_archivo_plano(Diccionario_4)
src.Proyecto_Dashboard.get_excel(Dataframe_4, "Euro.xlsx", "excel/auto")
print("Transformación a excel, cuarta api \n")


Diccionario_5 = src.Proyecto_Etl.Lista_Diccionario(respuesta_5, 1, "UT")
Dataframe_5 = src.Proyecto_Dashboard.get_archivo_plano(Diccionario_5)
src.Proyecto_Dashboard.get_excel(Dataframe_5, "Utm.xlsx", "excel/auto")
print("Transformación a excel, quinta api \n")


#Consulta a la base de datos
Consulta_1 = src.Proyecto_Dashboard.lectura_sql("SELECT Producto, Precio_promedio FROM precios_productos WHERE Grupo = 'Carne bovina'", engine)
src.Proyecto_Dashboard.get_grafico(Consulta_1, "Producto", "Precio_promedio", "Nombre de productos", "Precio promedio", "Alza del precio segun el tipo de producto")

conexion.commit()
cursor.close()
conexion.close()
engine.dispose()








