#Proyecto: Análisis de Precios al Consumidor
#Fuente de datos: ODEPA, vía Datos.gob.cl — Precios al Consumidor 2025
#Licencia: Creative Commons Attribution (CC BY)
#Última actualización de los datos: 28 de noviembre de 2025
#URL del dataset: https://datos.gob.cl/dataset/precios-consumidor1/resource/7f8f1255-a13b-4233-aad0-631054a8a025
import requests

#https://datos.gob.cl/api/3/action/datastore_search?resource_id=7f8f1255-a13b-4233-aad0-631054a8a025
#https://mindicador.cl/api/uf
#https://mindicador.cl/api/dolar
#https://mindicador.cl/api/euro
#https://mindicador.cl/api/utm


def get_request(Link, numero):
    URL = Link
    respuesta = requests.get(URL)
    print(respuesta, " ", numero) #Saber si el servidor responde
    datos = respuesta.json()
    return datos
