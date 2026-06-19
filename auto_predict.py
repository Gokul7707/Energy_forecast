"""Run an automated prediction via the shared API logic."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import datetime

import pandas as pd

from paths import LOG_FILE, LOGS_DIR, LOG_COLUMNS
from services.demand import get_latest_demand
from services.predictor import Predictor

predictor = Predictor()
latest = get_latest_demand()
prev_demand = latest["prev_demand"]
result = predictor.predict_now(prev_demand)

now = datetime.datetime.now()
log_row = {
    "timestamp": now.isoformat(),
    "prev_demand": prev_demand,
    "predicted": result["predicted_demand"],
    "actual": "",
    "hour": result["hour"],
    "dayofweek": result["day_of_week"],
    "weather_temp": result["weather_temp_C"],
}

LOGS_DIR.mkdir(parents=True, exist_ok=True)
log_df = pd.DataFrame([log_row], columns=LOG_COLUMNS)
write_header = not LOG_FILE.exists() or LOG_FILE.stat().st_size == 0
log_df.to_csv(LOG_FILE, mode="a", index=False, header=write_header)

print("Prediction logged:", log_row)
