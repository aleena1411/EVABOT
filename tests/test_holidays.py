from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

API_KEY = "evabot-emp001-local-key"


def test_get_holidays_success():
    response = client.get(
        "/api/v1/holidays",
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 200

    data = response.json()

    assert "total" in data
    assert "items" in data
    assert data["total"] >= 1


def test_get_holidays_by_country():
    response = client.get(
        "/api/v1/holidays",
        params={"country_code": "IN"},
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 200

    data = response.json()

    for holiday in data["items"]:
        assert holiday["country_code"] == "IN"


def test_get_holidays_by_city():
    response = client.get(
        "/api/v1/holidays",
        params={
            "country_code": "GB",
            "city": "London"
        },
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total"] >= 1

    for holiday in data["items"]:
        assert holiday["city"] == "London"


def test_get_holidays_by_date_range():
    response = client.get(
        "/api/v1/holidays",
        params={
            "country_code": "GB",
            "from_date": "2027-01-01",
            "to_date": "2027-03-31"
        },
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total"] == 2


def test_get_holidays_pagination():
    response = client.get(
        "/api/v1/holidays",
        params={
            "country_code": "GB",
            "from_date": "2027-01-01",
            "to_date": "2027-03-31",
            "limit": 1,
            "offset": 0
        },
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["limit"] == 1
    assert data["offset"] == 0
    assert len(data["items"]) == 1
    assert data["total"] == 2


def test_get_holidays_invalid_date_range():
    response = client.get(
        "/api/v1/holidays",
        params={
            "from_date": "2027-03-31",
            "to_date": "2027-01-01"
        },
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 400


def test_get_holidays_invalid_api_key():
    response = client.get(
        "/api/v1/holidays",
        headers={"x-api-key": "wrong-api-key"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid API key"


def test_get_holidays_missing_api_key():
    response = client.get("/api/v1/holidays")

    assert response.status_code == 422


def test_get_holidays_invalid_limit():
    response = client.get(
        "/api/v1/holidays",
        params={"limit": 0},
        headers={"x-api-key": API_KEY}
    )

    assert response.status_code == 422