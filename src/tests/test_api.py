from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_docs_exist():
    response = client.get("/openapi.json")
    assert response.status_code == 200


def test_register_and_login():
    test_email = "autotest_user_123@example.com"
    test_password = "password123"

    reg_response = client.post(
        "/auth/register",
        json={"email": test_email, "password": test_password}
    )
    assert reg_response.status_code in [201, 409]

    login_response = client.post(
        "/auth/login",
        data={"username": test_email, "password": test_password}
    )
    assert login_response.status_code == 200
    data = login_response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_protected_route_unauthorized():
    response = client.get("/profile")
    assert response.status_code == 401