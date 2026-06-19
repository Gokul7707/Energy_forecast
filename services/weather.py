"""Open-Meteo weather: live, forecast, and historical archive."""
from __future__ import annotations

import time
from datetime import datetime, timedelta
from typing import Dict

import pandas as pd
import requests

from config import WEATHER_LAT, WEATHER_LON, WEATHER_TIMEZONE
from paths import WEATHER_CACHE_PATH, MODEL_DIR


def get_current_temperature(
    lat: float = WEATHER_LAT,
    lon: float = WEATHER_LON,
) -> float:
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m&timezone={WEATHER_TIMEZONE}"
    )
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return float(response.json()["current"]["temperature_2m"])
    except (requests.RequestException, KeyError, TypeError, ValueError):
        return _seasonal_fallback(datetime.now())


def get_hourly_forecast(
    hours: int = 48,
    lat: float = WEATHER_LAT,
    lon: float = WEATHER_LON,
) -> Dict[datetime, float]:
    """Return hourly temperature forecast keyed by local datetime."""
    forecast_days = min(max(1, (hours + 23) // 24), 16)
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&hourly=temperature_2m&timezone={WEATHER_TIMEZONE}"
        f"&forecast_days={forecast_days}"
    )
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        payload = response.json()["hourly"]
        result: Dict[datetime, float] = {}
        for ts, temp in zip(payload["time"], payload["temperature_2m"]):
            if temp is None:
                continue
            dt = pd.Timestamp(ts).to_pydatetime()
            result[dt.replace(tzinfo=None)] = float(temp)
            if len(result) >= hours:
                break
        return result
    except (requests.RequestException, KeyError, TypeError, ValueError):
        now = datetime.now().replace(minute=0, second=0, microsecond=0)
        return {
            now + timedelta(hours=i): _seasonal_fallback(now + timedelta(hours=i))
            for i in range(1, hours + 1)
        }


def temperature_at(forecast: Dict[datetime, float], target: datetime) -> float:
    """Look up forecast temperature, falling back to nearest hour or seasonal estimate."""
    key = target.replace(minute=0, second=0, microsecond=0)
    if key in forecast:
        return forecast[key]
    if forecast:
        nearest = min(forecast.keys(), key=lambda k: abs((k - key).total_seconds()))
        return forecast[nearest]
    return _seasonal_fallback(target)


def _seasonal_fallback(when: datetime) -> float:
    """Rough seasonal temperature estimate for PJM East (°C)."""
    month = when.month
    hour = when.hour
    base = {1: 2, 2: 4, 3: 9, 4: 15, 5: 20, 6: 25, 7: 28, 8: 27, 9: 22, 10: 15, 11: 8, 12: 3}
    daily_swing = 4 * ((hour - 14) / 12)
    return base.get(month, 15) - daily_swing


def fetch_historical_weather(
    start: pd.Timestamp,
    end: pd.Timestamp,
    lat: float = WEATHER_LAT,
    lon: float = WEATHER_LON,
    cache_path=WEATHER_CACHE_PATH,
) -> pd.DataFrame:
    """Fetch hourly archive weather year-by-year and cache to CSV."""
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    frames = []

    if cache_path.exists():
        cached = pd.read_csv(cache_path, parse_dates=["Datetime"])
        cached_min, cached_max = cached["Datetime"].min(), cached["Datetime"].max()
        if cached_min <= start and cached_max >= end - pd.Timedelta(hours=1):
            mask = (cached["Datetime"] >= start) & (cached["Datetime"] <= end)
            return cached.loc[mask].set_index("Datetime")

    print(f"Fetching historical weather {start.date()} -> {end.date()} ...")
    for year in range(start.year, end.year + 1):
        chunk_start = max(start, pd.Timestamp(f"{year}-01-01"))
        chunk_end = min(end, pd.Timestamp(f"{year}-12-31 23:00:00"))
        if chunk_start > chunk_end:
            continue

        url = (
            "https://archive-api.open-meteo.com/v1/archive"
            f"?latitude={lat}&longitude={lon}"
            f"&start_date={chunk_start.strftime('%Y-%m-%d')}"
            f"&end_date={chunk_end.strftime('%Y-%m-%d')}"
            f"&hourly=temperature_2m&timezone={WEATHER_TIMEZONE}"
        )
        try:
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            hourly = response.json()["hourly"]
            chunk = pd.DataFrame({
                "Datetime": pd.to_datetime(hourly["time"]),
                "temperature": hourly["temperature_2m"],
            })
            chunk = chunk.dropna(subset=["temperature"])
            frames.append(chunk)
            print(f"  {year}: {len(chunk)} hours")
        except (requests.RequestException, KeyError, ValueError) as exc:
            print(f"  {year}: failed ({exc})")
        time.sleep(0.3)

    if not frames:
        raise RuntimeError("Could not fetch historical weather data")

    weather = pd.concat(frames, ignore_index=True)
    weather = weather.drop_duplicates(subset=["Datetime"]).sort_values("Datetime")
    weather.to_csv(cache_path, index=False)
    print(f"Weather cache saved -> {cache_path} ({len(weather)} rows)")
    return weather.set_index("Datetime")


def load_weather_for_training(demand_index: pd.DatetimeIndex) -> pd.Series:
    """Load or fetch weather aligned to demand timestamps."""
    start = pd.Timestamp(demand_index.min())
    end = pd.Timestamp(demand_index.max())

    needs_fetch = True
    if WEATHER_CACHE_PATH.exists():
        cached = pd.read_csv(WEATHER_CACHE_PATH, parse_dates=["Datetime"])
        cmin, cmax = cached["Datetime"].min(), cached["Datetime"].max()
        if cmin <= start and cmax >= end - pd.Timedelta(hours=1):
            needs_fetch = False
            weather_df = cached
        else:
            print("Weather cache incomplete - refreshing ...")

    if needs_fetch:
        weather_df = fetch_historical_weather(start, end).reset_index()

    weather_df = weather_df.set_index("Datetime").sort_index()
    aligned = weather_df["temperature"].reindex(
        demand_index, method="nearest", tolerance=pd.Timedelta("1h")
    )
    missing = int(aligned.isna().sum())
    if missing:
        aligned = aligned.interpolate(method="time").fillna(15.0)
        print(f"Warning: filled {missing} missing weather values")
    return aligned
