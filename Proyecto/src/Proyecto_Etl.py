#Tranformar, limpiar y corregir datos
from dateutil import parser

def seguridad_DDL(Columnas):
    Columnas_seguras = []
    for i in Columnas:
        Columna = i.replace("`", "").replace(" ", "_")
        Columnas_seguras.append(Columna)
    return Columnas_seguras

def none(Lista_Filas):
    Limite = 0
    Lista_Filas_Corregidas = []
    for i in Lista_Filas:
        Limite +=1
        if i is None or str(i).lower() in ("none", "null", ""):
            Lista_Filas_Corregidas.append(None)
        else:
            Lista_Filas_Corregidas.append(i)
    return Lista_Filas_Corregidas

def Lista_Nombre_Columnas(Diccionario): #Pasarlo al seguridad_DDL
    Lista_Nombres_Columnas = []
    for i in Diccionario["result"]["records"]:
        Nombre_Columna = i
        for l in Nombre_Columna:
            Lista_Nombres_Columnas.append(l)
        break
    return Lista_Nombres_Columnas


def identificador_PK(Diccionario):
    PK = ""
    for i in Diccionario["result"]["records"]:
        Nombre_Columna = i
        for l in Nombre_Columna:
            if l.lower().endswith("id") or l.lower().startswith("id"):
                PK = l
        break
    return PK


def Lista_Filas(Diccionario):
    Lista_Nombres_Columnas = []
    Lista_Filas_Instancias = []
    for i in Diccionario["result"]["records"]:
        Nombre_Columna = i
        for l in Nombre_Columna:
            Lista_Nombres_Columnas.append(l)
        break
    for i in Diccionario["result"]["records"]:
        for l in range(len(Lista_Nombres_Columnas)):
            Instancia = i[Lista_Nombres_Columnas[l]]
            if isinstance(Instancia, (float,str)) and (str(Instancia).lstrip("-+").replace(".", "",1).isdigit() or str(Instancia).lstrip("-+").replace(",", "",1).isdigit()):
                Instancia = str(Instancia).replace(",",".") #Aqui es necesario ya que la api es chilena, y en vez de punto se usa coma para valores flotantes
            
            Lista_Filas_Instancias.append(Instancia)
    #print(Lista_Filas_Instancias)
    
    return Lista_Filas_Instancias


def Lista_Tipo_atributo(Diccionario):
    Lista_Nombres_Columnas = []
    Lista_Filas_Instancias = []
    Lista_Tipo_atributos = []
    for i in Diccionario["result"]["records"]:
        Nombre_Columna = i
        for l in Nombre_Columna:
            Lista_Nombres_Columnas.append(l)
        break
    for i in Diccionario["result"]["records"]:
        for l in range(len(Lista_Nombres_Columnas)):
            Instancia = i[Lista_Nombres_Columnas[l]]
            Lista_Filas_Instancias.append(Instancia)
        break
    
    for i in Lista_Filas_Instancias:
        Valor = i
        if isinstance(Valor,str) and any(c in Valor for c in ("-", "T", ":", "/")): #Para verificar si es tal tipo, y el formato corresponda a fecha, sera True si tiene un de ellas
            try:
                fecha = parser.parse(Valor.strip())
                Lista_Tipo_atributos.append(" DATETIME")
            
            except (ValueError, TypeError): #Si detecta error
                Lista_Tipo_atributos.append(" VARCHAR(300)")
            
        elif isinstance(Valor,(int,str)) and str(Valor).lstrip("-+").isdigit(): #Detectar si es un int, quita el + o menos, y detectar que es un entero
            Valor = int(Valor)
            Lista_Tipo_atributos.append(" INT")
                
        elif isinstance(Valor,(float,str))and (str(Valor).lstrip("-+").replace(".", "",1).isdigit() or str(Valor).lstrip("-+").replace(",", "",1).isdigit()): #Para indentificar valores float con , y .
            Valor = float(str(Valor).replace(",","."))
            Lista_Tipo_atributos.append(" FLOAT")
                
        else:
            Lista_Tipo_atributos.append(" VARCHAR(300)")
            
                    

                
    return Lista_Tipo_atributos


    
def Lista_Nombre_Columnas_2Api(Diccionario): #Pasarlo al seguridad_DDL
    Lista_Nombres_Columnas = []
    for i in Diccionario["serie"]:
        Nombre_Columna = i
        for l in Nombre_Columna:
            Lista_Nombres_Columnas.append(l)
            
        break
    Lista_Nombres_Columnas.append("Id")
    return Lista_Nombres_Columnas 


def Lista_Filas_2Api(Diccionario, Prefijo_PK):
    Lista_Nombres_Columnas = []
    Lista_Filas_Instancias = []
    
    for i in Diccionario["serie"]:
        Nombre_Columna = i
        for l in Nombre_Columna:
            Lista_Nombres_Columnas.append(l)
        break
    identificador_numerico = 0
    for i in Diccionario["serie"]:
        sucesion = 0
        for l in range(len(Lista_Nombres_Columnas)+1):
            sucesion += 1
            if sucesion != 3:
                Instancia = i[Lista_Nombres_Columnas[l]]
                if isinstance(Instancia, str) and any(letras in Instancia for letras in("-","T",":","/")): #reconocer el tipo de valor de instancia y identificar el formato del valor a traves del recorrido de las letras para evaluar si existe tales string especificados en el in("-","T",":","/")
                    fecha = parser.parse(Instancia)
                    Instancia = fecha.strftime("%Y-%m-%d %H:%M:%S") #Para transformarlo al formato de mysql
                Lista_Filas_Instancias.append(Instancia)
            if sucesion == 3:
                identificador_numerico += 1
                identificador = Prefijo_PK + str(identificador_numerico)
                Lista_Filas_Instancias.append(identificador)
        sucesion = 0
    #Lista_Nombres_Columnas.append("Id")
    #print(Lista_Filas_Instancias)
    return Lista_Filas_Instancias


def Lista_Tipo_atributo_2Api(Diccionario, Prefijo_PK):
    Lista_Nombres_Columnas = []
    Lista_Filas_Instancias = []
    Lista_Tipo_atributos = []
    for i in Diccionario["serie"]:
        Nombre_Columna = i
        for l in Nombre_Columna:
            Lista_Nombres_Columnas.append(l)
        break
    identificador_numerico = 0
    for i in Diccionario["serie"]:
        sucesion = 0
        for l in range(len(Lista_Nombres_Columnas)+1):
            sucesion += 1
            if sucesion != 3:
                Instancia = i[Lista_Nombres_Columnas[l]]
                Lista_Filas_Instancias.append(Instancia)
            if sucesion == 3:
                identificador_numerico += 1
                identificador = Prefijo_PK + str(identificador_numerico)
                Lista_Filas_Instancias.append(identificador)
        sucesion = 0
        break
        
    for i in Lista_Filas_Instancias:
        Valor = i
        if isinstance(Valor,str) and any(c in Valor for c in ("-", "T", ":", "/")): #Para verificar si es tal tipo, y el formato corresponda a fecha, sera True si tiene un de ellas
            try:                
                fecha = parser.parse(Valor.strip())
                Lista_Tipo_atributos.append(" DATETIME")
            
            except (ValueError, TypeError): #Si detecta error
                Lista_Tipo_atributos.append(" VARCHAR(300)")
            
        elif isinstance(Valor,(int,str)) and str(Valor).lstrip("-+").isdigit(): #Detectar si es un int, quita el + o menos, y detectar que es un entero
            Valor = int(Valor)
            Lista_Tipo_atributos.append(" INT")
                
        elif isinstance(Valor,(float,str))and (str(Valor).lstrip("-+").replace(".", "",1).isdigit() or str(Valor).lstrip("-+").replace(",", "",1).isdigit()): #Par indentificar valores float con , y .
            Valor = float(str(Valor).replace(",","."))
            Lista_Tipo_atributos.append(" FLOAT")
                
        else:
            Lista_Tipo_atributos.append(" VARCHAR(300)")
            

                
    return Lista_Tipo_atributos



def Lista_Diccionario(respuesta, opcion, notacion):
    Lista_diccionario = {}
    if opcion == 0:
        Lista_atributos = Lista_Nombre_Columnas(respuesta)
        for i in Lista_atributos:
            Lista_Valor_Atributos = []
            for l in respuesta["result"]["records"]:
                Instancia = l[i] #Modificar para asignar valores correctos
                try:
                    if isinstance(Instancia,(int, str)) and str(Instancia).lstrip("-+").isdigit():#Verifica si es de tipo int o str y posterior si es un entero, quitandole el signo negativo o positivo
                        Instancia = int(Instancia)
                    
                    elif isinstance(Instancia,(float,str)):
                        Instancia = float(str(Instancia).replace(",", "."))
                        
                except ValueError:
                    Instancia = str(Instancia)
                    
                Lista_Valor_Atributos.append(Instancia)
            Lista_diccionario[i] = Lista_Valor_Atributos
            
    if opcion == 1:
        Lista_atributos = Lista_Nombre_Columnas_2Api(respuesta)
        Lista_filas = Lista_Filas_2Api(respuesta, notacion)
        Lista_Valor_Columnas = []
        conteo = 0
        for i in Lista_atributos:
            conteo_columna = conteo
            for l in range((len(Lista_filas)//len(Lista_atributos))):
                Lista_Valor_Columnas.append(Lista_filas[conteo_columna])
                conteo_columna += len(Lista_atributos)
            conteo_columna = 0
            conteo += 1
            Lista_diccionario[i] = Lista_Valor_Columnas
            Lista_Valor_Columnas = []

            
    return Lista_diccionario
