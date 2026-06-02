import httpx
import time

URLS = ["https://httpbin.org/delay/1"] * 5


def fetch_all(urls: list[str]) -> list[int]:
    with httpx.Client() as client:
        return [client.get(url).status_code for url in urls]


def main() -> None:
    start = time.time()

    results = fetch_all(URLS)

    end = time.time()

    print("Resultados:", results)
    print("Tiempo:", end - start)


if __name__ == "__main__":
    main()
