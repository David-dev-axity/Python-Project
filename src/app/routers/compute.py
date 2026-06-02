from fastapi import APIRouter
from src.app.services.compute_service import compute_sync, compute_parallel

router = APIRouter(prefix="/compute", tags=["Compute"])


@router.get("/sync")
def compute_sync_endpoint(n: int = 20_000_000):
    return compute_sync(n)


@router.get("/parallel")
def compute_parallel_endpoint(n: int = 20_000_000):
    return compute_parallel(n)
