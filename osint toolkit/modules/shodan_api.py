import os
from dotenv import load_dotenv
import shodan

# Cargar variables de entorno desde shodanapi.env
load_dotenv(dotenv_path="shodanapi.env")

# Leer la clave API de Shodan
API_KEY = os.getenv("SHODAN_API_KEY")

def query_shodan(ip):
    if not API_KEY:
        print("Error: No se encontró la clave API de Shodan. Verifica el archivo shodanapi.env.")
        return

    api = shodan.Shodan(API_KEY)
    try:
        host = api.host(ip)
        print(f"Información de Shodan para {ip}:")
        print(host)
        return host
    except shodan.APIError as e:
        print(f"Error en la consulta de Shodan: {e}")