import json
import re
from contextlib import contextmanager
from functools import wraps
from pathlib import Path

FORMATO_CUENTA = r"^[a-zA-Z0-9._%+-]+@proschool\.com$"  # Regex para validar el correo institucional con el dominio @proschool


# contextmanager lo utilizamos para poner lo que sucede antes de una accion, la accion en este caso es la lectura de json y sus resultados
# en el cual con yeld le sedemos el control al bloque de codigo que se escribe dentro del with
# y al final(finally) ponemos lo que debe pasar depues.
@contextmanager
def gestionar_reporte(titulo):
    print(f"\n{'=' * 40}")
    print(f"  INICIANDO: {titulo}")
    print(f"{'=' * 40}")
    try:
        yield  # en este caso con yeld se ejecuta el procesamiento de los alumnos y sus resultados
    finally:
        # esta arte se ejecuta al terminar el bloque with en este caso
        print(f"\n{'=' * 40}")
        print("  FIN DEL REPORTE")
        print(f"{'=' * 40}")


# generador por lotes de 2 en 2
def generar_lotes_estudiantes(lista_estudiantes, tamaño):
    """Divide la lista completa en lotes más pequeños."""
    for i in range(0, len(lista_estudiantes), tamaño):
        yield lista_estudiantes[i : i + tamaño]


# Creamos un decorador de validacion de archivo json
def validar_archivo_json(func):
    @wraps(func)  # Siempre que usemos un decorador debemos usar @wraps(func)
    def wrapper(
        ruta, *args, **kwargs
    ):  # *args, **kwargs Lo usamos para pasarle argumentos sin etiqueta(ej. *correos_ignorados) y **kwargs para argumentos con etiqueta
        archivo = Path(ruta)

        # valida si existe el archivo
        if not archivo.exists():
            print(f"El archivo {ruta} no existe.")
            return None

        # Valida si el archivo es un json
        if archivo.suffix != ".json":
            print(f"{ruta} no es un archivo .json.")
            return None

        return func(ruta, *args, **kwargs)

    return wrapper


def validar_correo(email: str) -> bool:
    return bool(re.match(FORMATO_CUENTA, email))


@validar_archivo_json  # Este decorador funciona para validar si el archivo json existe
def validar_calificacion_alumnos(rutaJsonFile: str, *correos_ignorados):
    resumen = {
        "total_alumnos_aprobaron": 0,
        "total_alumnos_no_aprobaron": 0,
        "errores": 0,
    }

    try:
        with gestionar_reporte("Procesamiento academico"):
            archivo = Path(rutaJsonFile)
            with archivo.open("r", encoding="utf-8") as f:
                datos = json.load(f)

            if not isinstance(datos, list):
                raise ValueError("El JSON debe ser una lista de alumnos.")

            contador_lotes = 1
            for lote in generar_lotes_estudiantes(datos, 2):
                print(f"\n--- Procesando Lote #{contador_lotes} ---")

                for tx in lote:
                    # Validamos los correos ignorados a través de wraper *args (*correos_ignorados)
                    if tx.get("email") in correos_ignorados:
                        print(f"Saltando a {tx.get('name')} (Correo en lista negra)")
                        continue

                    try:
                        match tx:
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
                                print(
                                    f"Acceso denegado: {e} no es un correo de ProSchool."
                                )

                            # para el ultimo caso datos incompletos
                            case _:
                                print(f"Estructura de datos inválida: {tx}")
                                resumen["errores"] += 1

                    except (ValueError, TypeError):
                        print(
                            f"Error: La calificación de {tx.get('grades')} no es un número válido."
                        )
                        resumen["errores"] += 1

                contador_lotes += 1

    except json.JSONDecodeError:
        print("CRITICAL: El archivo no tiene formato JSON válido")
    except Exception as e:
        print(f"CRITICAL: Error inesperado: {e}")

    return resumen


if __name__ == "__main__":
    print("--- INICIANDO PROCESAMIENTO ---")
    resultado = validar_calificacion_alumnos(
        "estudiantes.json", "spam@proschool.com", "test@proschool.com"
    )  # Vemos que pasamos los parametros de los correos ignorados(*correos_ignorados)

    # resultados
    print("\n--- RESUMEN FINAL ---")
    print(f"Alumnos que aprobaron{resultado['total_alumnos_aprobaron']}")
    print(f"Alumnos que reprobaron{resultado['total_alumnos_no_aprobaron']}")
    print(f"Transacciones fallidas: {resultado['errores']}")
