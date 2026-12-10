
import re
import unicodedata


def sanitizar(name):
    """
    Limpia el texto del usuario para identificar
    correctamente el nombre de la empresa.
    """

    # Convertir a minúsculas y eliminar acentos
    name = name.lower().strip()
    name = unicodedata.normalize("NFD", name)
    name = "".join(
        c for c in name
        if unicodedata.category(c) != "Mn"
    )

    # Eliminar signos de interrogación
    name = name.strip("¿?¡! ")

    # Palabras y expresiones que debemos eliminar
    prefixes = [
        "cual es ",
        "cuanto cuesta ",
        "cuanto vale ",
        "dime ",
        "quiero saber ",
        "precio ",
        "valor ",
        "stock ",
        "accion ",
        "acciones ",
        "actual ",
        "de ",
        "del ",
        "la ",
        "el ",
        "una ",
        "un ",
        "las ",
        "los "
    ]

    changed = True

    while changed:
        changed = False

        for prefix in prefixes:
            if name.startswith(prefix):
                name = name[len(prefix):].strip()
                changed = True

    # Eliminar espacios innecesarios
    name = re.sub(r"\s+", " ", name)

    return name.strip("¿?¡! ")
