
import os
import urllib.request
import urllib.parse
import json

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def enviar_mensaje(mensaje):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    datos = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": mensaje
    }).encode()

    req = urllib.request.Request(url, data=datos)

    with urllib.request.urlopen(req, timeout=30) as respuesta:
        resultado = json.loads(respuesta.read())

    print("Respuesta Telegram:", resultado)

if __name__ == "__main__":
    enviar_mensaje(
        "✅ ¡Bot de huellas conectado correctamente!\n"
        "Barcelona - Prueba de conexión."
    )

import os
import urllib.request
import urllib.parse
import json

# Configuración
TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

URL = "https://icp.administracionelectronica.gob.es/icpplus/index.html"


def enviar_mensaje(mensaje):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    datos = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": mensaje
    }).encode()

    req = urllib.request.Request(url, data=datos)

    with urllib.request.urlopen(req, timeout=20) as respuesta:
        return json.loads(respuesta.read())


def comprobar_web():
    try:
        req = urllib.request.Request(
            URL,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(req, timeout=20) as respuesta:
            return respuesta.status == 200

    except Exception as error:
        print("Error al consultar la web:", error)
        return False


if __name__ == "__main__":
    if comprobar_web():
        enviar_mensaje(
            "✅ Bot de huellas conectado.\n"
            "La web oficial de citas responde correctamente.\n"
            "Barcelona - Toma de huellas."
        )
        print("Conexión correcta")

    else:
        print("No se ha podido acceder al portal.")
