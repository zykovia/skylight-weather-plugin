from __future__ import annotations

import time

from flask import Flask, Response

from .config import CACHE_SECONDS, PORT, USER_AGENT, ZIP_CODE
from .geocode import zip_to_latlon
from .ics_builder import build_calendar
from .nws import NWSClient

app = Flask(__name__)
client = NWSClient(user_agent=USER_AGENT)

_cache: dict[str, object] = {
    "ics": None,
    "expires_at": 0.0,
    "lat": None,
    "lon": None,
    "forecast_url": None,
}


def _get_location() -> tuple[float, float]:
    if _cache["lat"] is None:
        _cache["lat"], _cache["lon"] = zip_to_latlon(ZIP_CODE)
    return _cache["lat"], _cache["lon"]


def _get_forecast_url(lat: float, lon: float) -> str:
    if _cache["forecast_url"] is None:
        _cache["forecast_url"] = client.get_forecast_url(lat, lon)
    return _cache["forecast_url"]


def _generate_ics() -> bytes:
    lat, lon = _get_location()
    forecast_url = _get_forecast_url(lat, lon)
    periods = client.get_forecast_periods(forecast_url)
    alerts = client.get_active_alerts(lat, lon)
    return build_calendar(periods, alerts).to_ical()


@app.route("/weather.ics")
def weather_ics() -> Response:
    now = time.monotonic()
    if _cache["ics"] is None or now >= _cache["expires_at"]:
        _cache["ics"] = _generate_ics()
        _cache["expires_at"] = now + CACHE_SECONDS
    return Response(_cache["ics"], mimetype="text/calendar")


def main() -> None:
    app.run(host="0.0.0.0", port=PORT)


if __name__ == "__main__":
    main()
