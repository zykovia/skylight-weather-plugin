from skylight_weather.ics_builder import build_calendar

FORECAST_PERIOD = {
    "number": 1,
    "name": "Today",
    "startTime": "2026-07-17T06:00:00-04:00",
    "endTime": "2026-07-17T18:00:00-04:00",
    "temperature": 88,
    "temperatureUnit": "F",
    "shortForecast": "Sunny",
    "detailedForecast": "Sunny, with a high near 88.",
}

ALERT = {
    "properties": {
        "id": "urn:oid:test-alert-1",
        "event": "Heat Advisory",
        "headline": "Heat advisory in effect",
        "onset": "2026-07-17T12:00:00-04:00",
        "ends": "2026-07-17T20:00:00-04:00",
    }
}


def test_build_calendar_includes_forecast_event():
    ics_text = build_calendar([FORECAST_PERIOD], []).to_ical().decode()

    assert "BEGIN:VEVENT" in ics_text
    assert "Sunny" in ics_text
    assert "forecast-1@skylight-weather-plugin" in ics_text


def test_build_calendar_includes_alert_event():
    ics_text = build_calendar([], [ALERT]).to_ical().decode()

    assert "Heat Advisory" in ics_text
    assert "urn:oid:test-alert-1@skylight-weather-plugin" in ics_text


def test_build_calendar_handles_no_events():
    ics_text = build_calendar([], []).to_ical().decode()

    assert "BEGIN:VCALENDAR" in ics_text
    assert "BEGIN:VEVENT" not in ics_text
