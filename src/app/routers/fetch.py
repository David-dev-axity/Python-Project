from fastapi import APIRouter
from src.app.services.fetch_service import fetch_urls

router = APIRouter(prefix="/fetch", tags=["Fetch"])


@router.post("/")
async def fetch_endpoint(urls: list[str]):
    return await fetch_urls(urls)


@router.post("/sync")
def fetch_endpoint_sync(urls: list[str]):
    return fetch_urls(urls)
