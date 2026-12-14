# MEMBER 1: Weather API and Forecast Data
# Retrieves weather data from Open-Meteo and converts it into a Forecast object.

from dataclasses import dataclass
from datetime import date
import requests


@dataclass
class Forecast:
    location: str
    forecast_date: str
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float
    precipitation_probability: int
    uv_index: float
    weather_code: int

    def summary(self) -> str:
        return (
            f"{self.location} on {self.forecast_date}: "
            f"{self.temperature:.1f}°C, humidity {self.humidity}%, "
            f"wind {self.wind_speed:.1f} km/h, rain chance "
            f"{self.precipitation_probability}%."
        )


class WeatherClient:
    """Finds coordinates with Open-Meteo Geocoding and gets a daily forecast."""

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
    FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

    def get_coordinates(self, location: str) -> tuple[float, float, str]:
        response = requests.get(
            self.GEOCODING_URL,
            params={"name": location, "count": 1, "language": "en", "format": "json"},
            timeout=15,
        )
        response.raise_for_status()
        results = response.json().get("results", [])
        if not results:
            raise ValueError(f"Could not find location: {location}")

        place = results[0]
        full_name = ", ".join(
            part for part in [place.get("name"), place.get("admin1"), place.get("country")]
            if part
        )
        return float(place["latitude"]), float(place["longitude"]), full_name

    def get_forecast(self, location: str, forecast_date: str | None = None) -> Forecast:
        if not forecast_date:
            forecast_date = date.today().isoformat()

        latitude, longitude, full_name = self.get_coordinates(location)
        response = requests.get(
            self.FORECAST_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "daily": (
                    "temperature_2m_max,apparent_temperature_max,relative_humidity_2m_mean,"
                    "wind_speed_10m_max,precipitation_probability_max,uv_index_max,weather_code"
                ),
                "timezone": "auto",
                "start_date": forecast_date,
                "end_date": forecast_date,
            },
            timeout=15,
        )
        response.raise_for_status()
        data = response.json().get("daily", {})

        if not data.get("time"):
            raise ValueError("No forecast data is available for the selected date.")

        return Forecast(
            location=full_name,
            forecast_date=data["time"][0],
            temperature=float(data["temperature_2m_max"][0]),
            feels_like=float(data["apparent_temperature_max"][0]),
            humidity=int(data["relative_humidity_2m_mean"][0]),
            wind_speed=float(data["wind_speed_10m_max"][0]),
            precipitation_probability=int(data["precipitation_probability_max"][0] or 0),
            uv_index=float(data["uv_index_max"][0]),
            weather_code=int(data["weather_code"][0]),
        )
