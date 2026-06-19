import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import csv
import datetime
from statistics import mean
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from config import API_BASE_URL
from paths import LOG_FILE, LOGS_DIR, LOG_COLUMNS
from services.demand import get_demand_stats, get_latest_demand, get_recent_demand
from services.predictor import Predictor
from services.weather import get_current_temperature

app = FastAPI(
    title="Energy Demand Forecast API",
    description="Dynamic full-stack energy demand forecasting for PJM East",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

predictor = Predictor()


class DemandRequest(BaseModel):
    prev_demand: Optional[float] = Field(None, ge=0, description="Auto-loaded from dataset if omitted")
    actual_next_demand: Optional[float] = Field(None, ge=0)


def append_prediction_log(
    prev_demand: float,
    predicted: float,
    actual: Optional[float],
    hour: int,
    dayofweek: int,
    weather: float,
) -> None:
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    write_header = not LOG_FILE.exists() or LOG_FILE.stat().st_size == 0
    with open(LOG_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if write_header:
            writer.writerow(LOG_COLUMNS)
        writer.writerow([
            datetime.datetime.now().isoformat(),
            prev_demand,
            predicted,
            actual if actual is not None else "",
            hour,
            dayofweek,
            weather,
        ])


def compute_mean_absolute_error() -> Optional[float]:
    if not LOG_FILE.exists():
        return None
    try:
        with open(LOG_FILE, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            errors = []
            for row in reader:
                try:
                    pred_val = float(row["predicted"])
                    actual_val = float(row["actual"])
                    errors.append(abs(pred_val - actual_val))
                except (KeyError, TypeError, ValueError):
                    continue
            return round(mean(errors), 2) if errors else None
    except OSError:
        return None


def _trend(predicted: float, prev_demand: float) -> str:
    if predicted > prev_demand:
        return "Rising"
    if predicted < prev_demand:
        return "Falling"
    return "Stable"


def _accuracy_label(error: float) -> str:
    if error < 200:
        return "Very Accurate"
    if error < 500:
        return "Moderate"
    return "Needs Improvement"


@app.get("/health")
def health_check():
    return {"status": "ok", "api_url": API_BASE_URL}


@app.get("/latest-demand")
def latest_demand():
    try:
        return get_latest_demand()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/demand/recent")
def recent_demand(hours: int = Query(24, ge=1, le=168)):
    try:
        df = get_recent_demand(hours)
        return {
            "hours": hours,
            "stats": get_demand_stats(hours),
            "data": [
                {"timestamp": ts.isoformat(), "demand_mw": round(float(row["PJME_MW"]), 2)}
                for ts, row in df.iterrows()
            ],
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/weather/current")
def current_weather():
    temp = get_current_temperature()
    return {"temperature_c": temp, "source": "open-meteo"}


@app.get("/model/info")
def model_info():
    try:
        return predictor.model_info()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/forecast")
def forecast(
    hours: int = Query(6, ge=1, le=48),
    prev_demand: Optional[float] = Query(None, ge=0),
):
    try:
        if prev_demand is None:
            prev_demand = get_latest_demand()["prev_demand"]
        forecasts = predictor.predict_horizon(prev_demand, hours=hours)
        return {
            "prev_demand": prev_demand,
            "hours": hours,
            "forecasts": forecasts,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/predict")
def predict_demand(data: DemandRequest):
    try:
        prev_demand = data.prev_demand
        if prev_demand is None:
            prev_demand = get_latest_demand()["prev_demand"]

        result = predictor.predict_now(prev_demand)
        predicted = result["predicted_demand"]
        result["demand_trend"] = _trend(predicted, prev_demand)

        if data.actual_next_demand is not None:
            actual = data.actual_next_demand
            error = abs(predicted - actual)
            result["actual_next_demand"] = actual
            result["prediction_error"] = round(error, 2)
            result["accuracy"] = _accuracy_label(error)

            append_prediction_log(
                prev_demand,
                predicted,
                actual,
                result["hour"],
                result["day_of_week"],
                result["weather_temp_C"],
            )
            mae = compute_mean_absolute_error()
            if mae is not None:
                result["mean_absolute_error"] = mae

        return result

    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
