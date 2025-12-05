import requests

def obtener_chiste():
    """Obtiene un chiste aleatorio desde JokeAPI (en español si es posible)."""
    url = "https://v2.jokeapi.dev/joke/Any?lang=es"
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            if data.get("type") == "single":
                return data.get("joke")
            elif data.get("type") == "twopart":
                return f"{data.get('setup')}\n{data.get('delivery')}"
            else:
                return "[Chiste recibido pero formato desconocido]"
        else:
            return "No se pudo conectar al servicio de chistes (código HTTP)"
    except Exception:
        return "No se pudo conectar al servicio de chistes"

if __name__ == "__main__":
    print(obtener_chiste())
