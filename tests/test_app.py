from skylight_weather import app as app_module


def test_weather_ics_endpoint(monkeypatch):
    monkeypatch.setattr(
        app_module, "_generate_ics", lambda: b"BEGIN:VCALENDAR\nEND:VCALENDAR\n"
    )
    app_module._cache["ics"] = None
    app_module._cache["expires_at"] = 0.0

    client = app_module.app.test_client()
    response = client.get("/weather.ics")

    assert response.status_code == 200
    assert response.mimetype == "text/calendar"
    assert b"BEGIN:VCALENDAR" in response.data


def test_weather_ics_uses_cache(monkeypatch):
    calls = []

    def fake_generate():
        calls.append(1)
        return b"BEGIN:VCALENDAR\nEND:VCALENDAR\n"

    monkeypatch.setattr(app_module, "_generate_ics", fake_generate)
    app_module._cache["ics"] = None
    app_module._cache["expires_at"] = 0.0

    client = app_module.app.test_client()
    client.get("/weather.ics")
    client.get("/weather.ics")

    assert len(calls) == 1
