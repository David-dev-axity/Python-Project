import asyncio
import httpx
import time

URLS = ["https://httpbin.org/delay/1"] * 5


async def fetch(client, url):
    response = await client.get(url)
    return response.status_code


async def main():
    start = time.time()

    async with httpx.AsyncClient() as client:
        tasks = [fetch(client, url) for url in URLS]
        results = await asyncio.gather(*tasks)

    end = time.time()

    print("Resultados:", results)
    print("Tiempo:", end - start)


if __name__ == "__main__":
    asyncio.run(main())
