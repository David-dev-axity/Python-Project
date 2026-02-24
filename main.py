from datetime import datetime


def mi_funcion_con_estilo_feo(nombre):
    date = datetime.now()
    print(f"Hola {nombre}, hoy es {date}")
    return None


if __name__ == "__main__":
    mi_funcion_con_estilo_feo("David")
