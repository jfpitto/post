import os
from instagrapi import Client
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()
INSTAGRAM_USER = os.getenv("INSTAGRAM_USER")
INSTAGRAM_PASS = os.getenv("INSTAGRAM_PASS")

def guardar_sesion():
    cl = Client()
    try:
        cl.login(INSTAGRAM_USER, INSTAGRAM_PASS)
        cl.dump_settings("session.json")
        print("✅ Sesión guardada en session.json")
    except Exception as e:
        print("⚠️ Error al iniciar sesión:", e)

if __name__ == "__main__":
    guardar_sesion()
