from dotenv import load_dotenv
import os

load_dotenv() #Abrir entorno virtual, el .env

#Para sacar los valores del entorno virtual
host = os.getenv ("host")
user = os.getenv ("user")
password = os.getenv("password")
port = os.getenv("port")
database = os.getenv("database")
