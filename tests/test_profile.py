from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_employee_profile_emp001():
    response = client.get(
        "/api/v1/me/profile",
        headers={"x-api-key": "evabot-emp001-local-key"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["employee_code"] == "EMP001"
    assert data["first_name"] == "Alex"
    assert data["country"] == "India"
    assert data["department"] == "Engineering"
    assert data["reporting_manager"] == "Taylor Smith"


def test_get_employee_profile_emp002():
    response = client.get(
        "/api/v1/me/profile",
        headers={"x-api-key": "evabot-emp002-local-key"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["employee_code"] == "EMP002"
    assert data["first_name"] == "Jordan"
    assert data["country"] == "United Kingdom"


def test_get_employee_profile_invalid_api_key():
    response = client.get(
        "/api/v1/me/profile",
        headers={"x-api-key": "wrong-api-key"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid API key"


def test_get_employee_profile_missing_api_key():
    response = client.get("/api/v1/me/profile")

    assert response.status_code == 422