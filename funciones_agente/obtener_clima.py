
import requests
import re
from urllib.parse import quote


def obtener_clima(driver, user_input):
    """
    Obtiene la temperatura actual de una ciudad.
    """

    city = re.sub(
        r"^.*?(?:temperatura|clima|tiempo)\s*(?:actual\s+)?(?:(?:en|de)\s+)?",
        "",
        user_input,
        flags=re.IGNORECASE
    )

    city = city.strip(" ¿?¡!.")

    if not city:
        return "Por favor, indica el nombre de una ciudad."

    try:
        response = requests.get(
            f"https://wttr.in/{quote(city)}",
            params={"format": "%t"},
            timeout=10
        )

        if response.status_code == 200:
            temperatura = response.text.strip()

            if re.fullmatch(r"[+-]?\d+°C", temperatura):
                temperatura = temperatura.lstrip("+")
                return f"La temperatura actual en {city.title()} es de {temperatura}."

        return "No se pudo obtener la temperatura de esa ciudad."

    except requests.RequestException:
        return "Error de conexión al consultar el clima."
