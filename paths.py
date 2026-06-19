"""Shared project paths — import from project root regardless of cwd."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
MODEL_DIR = PROJECT_ROOT / "model"
LOGS_DIR = PROJECT_ROOT / "logs"
MODEL_PATH = MODEL_DIR / "lgb_model.joblib"
MODEL_META_PATH = MODEL_DIR / "model_meta.json"
DATA_PATH = MODEL_DIR / "PJME_hourly.csv"
WEATHER_CACHE_PATH = MODEL_DIR / "weather_hourly.csv"
LOG_FILE = LOGS_DIR / "predictions.csv"

LOG_COLUMNS = [
    "timestamp",
    "prev_demand",
    "predicted",
    "actual",
    "hour",
    "dayofweek",
    "weather_temp",
]
