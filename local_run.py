from fastapi import FastAPI
from src.app.routers import fetch, compute


# levantar el proyecto en fastApi
# uvicorn local_run:app --reload

app = FastAPI()

app.include_router(fetch.router)
app.include_router(compute.router)
