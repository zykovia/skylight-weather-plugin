from skylight_weather import geocode


class FakeResponse:
    def __init__(self, json_data):
        self._json = json_data

    def json(self):
        return self._json

    def raise_for_status(self):
        pass


def test_zip_to_latlon(monkeypatch):
    def fake_get(url, timeout=10):
        assert "27502" in url
        return FakeResponse({"places": [{"latitude": "35.5", "longitude": "-78.7"}]})

    monkeypatch.setattr(geocode.requests, "get", fake_get)

    lat, lon = geocode.zip_to_latlon("27502")

    assert lat == 35.5
    assert lon == -78.7
