import requests

NWS_BASE = "https://api.weather.gov"


class NWSClient:
    def __init__(self, user_agent: str) -> None:
        self.session = requests.Session()
        self.session.headers["User-Agent"] = user_agent
        self.session.headers["Accept"] = "application/geo+json"

    def get_forecast_url(self, lat: float, lon: float) -> str:
        response = self.session.get(f"{NWS_BASE}/points/{lat:.4f},{lon:.4f}", timeout=10)
        response.raise_for_status()
        return response.json()["properties"]["forecast"]

    def get_forecast_periods(self, forecast_url: str) -> list[dict]:
        response = self.session.get(forecast_url, timeout=10)
        response.raise_for_status()
        return response.json()["properties"]["periods"]

    def get_active_alerts(self, lat: float, lon: float) -> list[dict]:
        response = self.session.get(
            f"{NWS_BASE}/alerts/active",
            params={"point": f"{lat},{lon}"},
            timeout=10,
        )
        response.raise_for_status()
        return response.json()["features"]
