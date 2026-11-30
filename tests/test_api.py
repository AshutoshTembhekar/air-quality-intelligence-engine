import sys
from pathlib import Path
from fastapi.testclient import TestClient
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from api import app

client = TestClient(app)


def test_openapi_schema_exposes_aqi_endpoint():
    """Verify FastAPI OpenAPI schema registers the AQI calculation endpoint."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/api/v1/aqi/calculate" in response.json().get("paths", {})


def test_calculate_aqi_moderate_co_dominant():
    """Verify exact CPCB sub-index calculation and CO dominant pollutant attribution."""
    payload = {
        "pm25": 54.7,
        "pm10": 84.7,
        "no2": 42.4,
        "so2": 11.5,
        "co": 2.18,
        "nox": 91.8,
        "vocs": 112.2,
        "co2": 439.3,
        "temperature": 30.5,
    }
    response = client.post("/api/v1/aqi/calculate", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["overall_aqi"] == pytest.approx(103.1, abs=0.5)
    assert data["category"] == "Moderate"
    assert data["dominant_pollutant"] == "CO"
    for pollutant in ("PM2.5", "PM10", "NO2", "SO2", "CO"):
        assert pollutant in data["sub_indices"]


def test_calculate_aqi_good_scenario():
    """Verify low pollutant concentrations classify as Good (0-50)."""
    payload = {
        "pm25": 10.0,
        "pm10": 20.0,
        "no2": 10.0,
        "so2": 5.0,
        "co": 0.4,
        "nox": 15.0,
        "vocs": 30.0,
        "co2": 400.0,
        "temperature": 24.0,
    }
    response = client.post("/api/v1/aqi/calculate", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert 0 <= data["overall_aqi"] <= 50
    assert data["category"] == "Good"


def test_invalid_payload_triggers_pydantic_422():
    """Verify malformed request payloads are rejected with HTTP 422."""
    bad_payload = {
        "pm25": "not-a-number",
        "pm10": 84.7,
    }
    response = client.post("/api/v1/aqi/calculate", json=bad_payload)
    assert response.status_code == 422