import os

ZIP_CODE = os.environ.get("SKYLIGHT_WEATHER_ZIP", "27502")

# The NWS API requires a User-Agent that identifies the application and a
# contact method, per https://www.weather.gov/documentation/services-web-api
USER_AGENT = os.environ.get(
    "SKYLIGHT_WEATHER_USER_AGENT",
    "skylight-weather-plugin (contact: set SKYLIGHT_WEATHER_USER_AGENT)",
)

CACHE_SECONDS = int(os.environ.get("SKYLIGHT_WEATHER_CACHE_SECONDS", "1800"))
PORT = int(os.environ.get("SKYLIGHT_WEATHER_PORT", "8000"))
