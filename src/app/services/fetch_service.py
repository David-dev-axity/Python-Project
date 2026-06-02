import asyncio
import httpx

semaphore = asyncio.Semaphore(3)


async def fetch_urls(urls: list[str]):
    async with httpx.AsyncClient() as client:

        async def fetch(url: str):
            async with semaphore:
                response = await client.get(url)
                return {
                    "url": url,
                    "status": response.status_code,
                }

        tasks = [fetch(url) for url in urls]
        return await asyncio.gather(*tasks)
