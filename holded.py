"""
holded.py
-----------
Funciones básicas para hablar con la API de Holded.
Aquí guardamos las "herramientas" que reutilizaremos: leer la clave,
enviar peticiones, etc. No se ejecuta solo; lo usan los otros archivos.
"""

import os
import json
import urllib.request
import urllib.error

# Dirección base de la API de Holded (la "puerta" a la que llamamos).
BASE_URL = "https://api.holded.com/api/invoicing/v1"


def leer_api_key():
    """Lee tu clave secreta desde el archivo .env (sin compartirla)."""
    ruta_env = os.path.join(os.path.dirname(__file__), ".env")
    with open(ruta_env, "r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if linea.startswith("HOLDED_API_KEY="):
                return linea.split("=", 1)[1].strip()
    raise RuntimeError("No encontré HOLDED_API_KEY en el archivo .env")


def pedir(metodo, ruta, datos=None):
    """
    Envía una petición a Holded.
    - metodo: "GET" para preguntar, "POST" para crear.
    - ruta: el trozo final de la dirección, p.ej. "/contacts".
    - datos: un diccionario con la información a enviar (al crear).
    Devuelve la respuesta de Holded ya traducida a un diccionario de Python.
    """
    url = BASE_URL + ruta
    cabeceras = {
        "key": leer_api_key(),          # nuestra identificación
        "Accept": "application/json",   # "respóndeme en JSON, por favor"
        "Content-Type": "application/json",
    }

    cuerpo = json.dumps(datos).encode("utf-8") if datos is not None else None
    peticion = urllib.request.Request(url, data=cuerpo, headers=cabeceras, method=metodo)

    try:
        with urllib.request.urlopen(peticion) as respuesta:
            return json.loads(respuesta.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        # Si Holded se queja, mostramos el motivo para entenderlo.
        detalle = e.read().decode("utf-8")
        raise RuntimeError(f"Holded devolvió un error {e.code}: {detalle}")
