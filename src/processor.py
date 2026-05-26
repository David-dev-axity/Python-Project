import json
from .exceptions import ArchivoInvalidoError
from .utils import validar_email

def cargar_usuarios(ruta: str):
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        raise ArchivoInvalidoError("El archivo no existe")
    except json.JSONDecodeError:
        raise ArchivoInvalidoError("El archivo no es JSON válido")

def procesar_usuarios(usuarios: list):
    adultos = []
    menores = []

    for usuario in usuarios:
        match usuario:
            case {"nombre": nombre, "edad": edad, "email": email}:
                if not validar_email(email):
                    print(f"Email inválido: {email}")
                    continue

                if edad >= 18:
                    adultos.append(nombre)
                else:
                    menores.append(nombre)
            case _:
                print("Estructura inválida detectada")

    return adultos, menores