from fastapi import FastAPI
from src.app.routers import auth, orders, users
from src.app.db.base import Base
from src.app.db.session import engine

# levantar el proyecto en fastApi
# uvicorn local_run:app --reload

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(orders.router)
app.include_router(users.router)
