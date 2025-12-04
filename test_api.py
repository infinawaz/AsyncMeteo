from fastapi.testclient import TestClient
from app import app
import pytest

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]

def test_get_weather_london():
    response = client.get("/api/weather?city=London")
    assert response.status_code == 200
    data = response.json()
    assert data["city"] == "London"
    assert "weather" in data
    assert "temperature" in data["weather"]
    assert "aqi" in data

def test_get_weather_invalid_city():
    response = client.get("/api/weather?city=InvalidCityName12345")
    assert response.status_code == 404

if __name__ == "__main__":
    # Simple manual run if pytest is not installed/used
    try:
        test_read_main()
        print("test_read_main passed")
        test_get_weather_london()
        print("test_get_weather_london passed")
        test_get_weather_invalid_city()
        print("test_get_weather_invalid_city passed")
    except AssertionError as e:
        print(f"Test failed: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
