import json
import re
from pathlib import Path


FORMATO_CUENTA = r"^[a-zA-Z0-9._%+-]+@proschool\.com$"  # Regex para validar el correo institucional con el dominio @proschool


def validar_correo(email: str) -> bool:
    return bool(re.match(FORMATO_CUENTA, email))


def validar_calificacion_alumnos(rutaJsonFile: str):
    resumen = {
        "total_alumnos_aprobaron": 0,
        "total_alumnos_no_aprobaron": 0,
        "errores": 0,
    }

    try:
        archivo = Path(rutaJsonFile)
        with archivo.open("r", encoding="utf-8") as f:
            datos = json.load(f)

        if not isinstance(datos, list):
            raise ValueError("El JSON debe ser una lista de alumnos.")

        for tx in datos:
            try:
                match tx:
                    # Si el correo es válido y calificacion mayor a 7
                    case {"name": n, "email": e, "grades": g} if validar_correo(
                        e
                    ) and float(g) >= 70:
                        resumen["total_alumnos_aprobaron"] += 1
                        print(f"{n} aprobo con la calificacion de {g}")

                        # Si el correo es válido y calificacion menor a 7
                    case {"name": n, "email": e, "grades": g} if validar_correo(
                        e
                    ) and float(g) < 70:
                        resumen["total_alumnos_no_aprobaron"] += 1
                        print(f"{n} ({e}) REPROBÓ con: {g}")

                    # Si el correo no es valido
                    case {"name": n, "email": e}:
                        print(f"Acceso denegado: {e} no es un correo de ProSchool.")

                    # para el ultimo caso datos incompletos
                    case _:
                        print(f"Estructura de datos inválida: {tx}")
                        resumen["errores"] += 1

            except (ValueError, TypeError):
                print(
                    f"Error: La calificación de {tx.get('grades')} no es un número válido."
                )

        # Manejo robusto de excepciones
    except FileNotFoundError:
        print(f"CRITICAL: No se encontró el archivo en {rutaJsonFile}")
    except json.JSONDecodeError:
        print("CRITICAL: El archivo no tiene formato JSON válido")
    except Exception as e:
        print(f"CRITICAL: Error inesperado: {e}")

    return resumen


if __name__ == "__main__":
    print("--- INICIANDO PROCESAMIENTO ---")
    resultado = validar_calificacion_alumnos("estudiantes.json")

    # resultados finales
    print("\n--- RESUMEN FINAL ---")
    print(f"Alumnos que aprobaron{resultado['total_alumnos_aprobaron']}")
    print(f"Alumnos que reprobaron{resultado['total_alumnos_no_aprobaron']}")
    print(f"Transacciones fallidas: {resultado['errores']}")
