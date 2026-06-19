import os

API_HOST = os.getenv("API_HOST", "127.0.0.1")
API_PORT = int(os.getenv("API_PORT", "8000"))
API_BASE_URL = os.getenv("API_BASE_URL", f"http://{API_HOST}:{API_PORT}")

# Use embedded model in Streamlit when no separate API is deployed (e.g. Streamlit Cloud)
USE_DIRECT_MODEL = os.getenv("USE_DIRECT_MODEL", "").lower() in ("1", "true", "yes")

WEATHER_LAT = float(os.getenv("WEATHER_LAT", "40.71"))
WEATHER_LON = float(os.getenv("WEATHER_LON", "-74.00"))
WEATHER_TIMEZONE = os.getenv("WEATHER_TIMEZONE", "America/New_York")

FEATURE_COLUMNS = ["hour", "dayofweek", "prev_demand", "is_weekend", "temperature"]
