import time
from contextlib import contextmanager


@contextmanager
def medir_tiempo(nombre_operacion="Operación"):
    inicio = time.perf_counter()
    yield
    fin = time.perf_counter()

    print(f"{nombre_operacion} tomó {fin - inicio:.4f} segundos")