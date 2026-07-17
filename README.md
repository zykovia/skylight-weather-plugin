# Skylight Weather Plugin

Serves an `.ics` calendar feed of weather forecasts and active alerts for a
US ZIP code, using the free National Weather Service API. Skylight Calendar
(and any calendar app) can subscribe to this feed by URL, so weather shows
up alongside your other calendars.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Configure

Set these environment variables before running (all optional, defaults shown):

```bash
export SKYLIGHT_WEATHER_ZIP=27502
export SKYLIGHT_WEATHER_USER_AGENT="skylight-weather-plugin (contact: you@example.com)"
export SKYLIGHT_WEATHER_CACHE_SECONDS=1800
export SKYLIGHT_WEATHER_PORT=8000
```

`SKYLIGHT_WEATHER_USER_AGENT` should identify you — the NWS API requires a
descriptive User-Agent with a contact method
([usage policy](https://www.weather.gov/documentation/services-web-api)).

## Run

```bash
python -m skylight_weather.app
# or, after install:
skylight-weather
```

This starts a server on `http://0.0.0.0:8000/weather.ics`. Each request
serves a cached feed, refreshed at most every `SKYLIGHT_WEATHER_CACHE_SECONDS`
(default 30 min), so it doesn't hammer the NWS API.

## Subscribe from Skylight

Skylight's server needs to reach this URL over the internet — `localhost`
won't work. Options:

- Run this on a machine with a public IP or port-forwarded router.
- Deploy it to a small always-on host (Fly.io, Render, a home server, a
  Raspberry Pi with port forwarding, etc.).
- For quick testing, tunnel it with something like `ngrok http 8000` and use
  the tunnel's HTTPS URL.

Then in the Skylight app: **Settings → Calendars → Add Calendar → Subscribe
via URL**, and paste `https://<your-host>/weather.ics`.

## Tests

```bash
pytest
```
