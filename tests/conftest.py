import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.app.db.base import Base
from src.app.db.session import get_db
from local_run import app

# ✅ Base temporal SOLO para tests
TEST_DATABASE_URL = "sqlite:///./test_test.db"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


@pytest.fixture(scope="function")
def client():
    # Crear tablas
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as c:
        yield c

    # Limpiar tablas después del test
    Base.metadata.drop_all(bind=engine)

    # Borrar archivo físico
    Base.metadata.drop_all(bind=engine)
