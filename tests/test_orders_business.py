from fastapi.testclient import TestClient
from local_run import app

client = TestClient(app)


def test_cannot_create_order_with_negative_amount(client):
    # Crear usuario
    client.post("/users/", json={"email": "neg@test.com", "password": "123456"})

    # Login
    login = client.post(
        "/auth/login", data={"username": "neg@test.com", "password": "123456"}
    )

    token = login.json()["access_token"]

    # Intentar crear order negativa
    response = client.post(
        "/orders/", json={"amount": -100}, headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 400
