from fastapi import FastAPI
from app.routers import auth, orders, users
from app.db.base import Base
from app.db.session import engine
from app.routers.ml import router as ml_router

# levantar el proyecto en fastApi
# uvicorn local_run:app --reload

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(orders.router)
app.include_router(users.router)
app.include_router(ml_router)
