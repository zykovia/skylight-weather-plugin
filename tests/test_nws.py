import requests

from skylight_weather.nws import NWSClient


class FakeResponse:
    def __init__(self, json_data):
        self._json = json_data

    def json(self):
        return self._json

    def raise_for_status(self):
        pass


def test_get_forecast_url(monkeypatch):
    def fake_get(self, url, params=None, timeout=10):
        assert "/points/35.5000,-78.7000" in url
        return FakeResponse(
            {"properties": {"forecast": "https://api.weather.gov/gridpoints/RAH/1,1/forecast"}}
        )

    monkeypatch.setattr(requests.Session, "get", fake_get)

    client = NWSClient(user_agent="test-agent")
    url = client.get_forecast_url(35.5, -78.7)

    assert url == "https://api.weather.gov/gridpoints/RAH/1,1/forecast"


def test_get_active_alerts(monkeypatch):
    def fake_get(self, url, params=None, timeout=10):
        assert url.endswith("/alerts/active")
        assert params == {"point": "35.5,-78.7"}
        return FakeResponse({"features": [{"properties": {"event": "Heat Advisory"}}]})

    monkeypatch.setattr(requests.Session, "get", fake_get)

    client = NWSClient(user_agent="test-agent")
    alerts = client.get_active_alerts(35.5, -78.7)

    assert alerts[0]["properties"]["event"] == "Heat Advisory"
