from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

API_KEY = "evabot-emp001-local-key"


def test_get_policies_success():
    response = client.get(
        "/api/v1/policies",
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 200

    data = response.json()

    assert "total" in data
    assert "items" in data
    assert data["total"] >= 1


def test_get_policies_by_country():
    response = client.get(
        "/api/v1/policies",
        params={"country_code": "IN"},
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total"] >= 1

    for policy in data["items"]:
        assert policy["country_code"] == "IN"


def test_get_policies_pagination():
    response = client.get(
        "/api/v1/policies",
        params={
            "country_code": "IN",
            "limit": 1,
            "offset": 0
        },
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["limit"] == 1
    assert data["offset"] == 0
    assert len(data["items"]) <= 1


def test_get_policies_invalid_api_key():
    response = client.get(
        "/api/v1/policies",
        headers={"x-api-key": "wrong-api-key"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid API key"


def test_get_policies_missing_api_key():
    response = client.get("/api/v1/policies")

    assert response.status_code == 422


def test_get_policies_invalid_limit():
    response = client.get(
        "/api/v1/policies",
        params={"limit": 0},
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 422