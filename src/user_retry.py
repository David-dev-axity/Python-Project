import time
from functools import wraps


def retry(intentos=3, delay=1):
    def decorador(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for intento in range(intentos):
                try:
                    print(f"Intento {intento + 1}...")
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Error: {e}")
                    if intento == intentos - 1:
                        print("Se agotaron los intentos.")
                        raise
                    time.sleep(delay)
        return wrapper
    return decorador