import requests

ZIPPOPOTAM_URL = "https://api.zippopotam.us/us/{zip_code}"


def zip_to_latlon(zip_code: str) -> tuple[float, float]:
    response = requests.get(ZIPPOPOTAM_URL.format(zip_code=zip_code), timeout=10)
    response.raise_for_status()
    place = response.json()["places"][0]
    return float(place["latitude"]), float(place["longitude"])
