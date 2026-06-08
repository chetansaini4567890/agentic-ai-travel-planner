import requests


def get_weather_forecast(latitude: float, longitude: float) -> dict:
    """
    Fetch daily weather forecast from Open-Meteo API.
    """
    url = "https://api.open-meteo.com/v1/forecast?latitude=15.2993&longitude=74.1240&daily=temperature_2m_max&timezone=auto"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "weathercode,temperature_2m_max,temperature_2m_min",
        "timezone": "auto"
    }

    try:
        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        return {"error": str(error)}
    