from concurrent.futures import ProcessPoolExecutor
import time


def heavy_computation(n: int) -> int:
    return sum(i * i for i in range(n))


def compute_sync(n: int):
    start = time.time()
    result = heavy_computation(n)
    end = time.time()

    return {"result": result, "time": end - start, "mode": "sync"}


def compute_parallel(n: int):
    start = time.time()

    with ProcessPoolExecutor() as executor:
        results = list(executor.map(heavy_computation, [n] * 4))

    end = time.time()

    return {"result": results, "time": end - start, "mode": "process_pool"}
