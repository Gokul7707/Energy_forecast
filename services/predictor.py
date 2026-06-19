"""Shared ML prediction logic used by API, CLI, and training."""
from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional

import joblib
import pandas as pd

from config import FEATURE_COLUMNS
from paths import MODEL_PATH, MODEL_META_PATH
from services.weather import get_current_temperature, get_hourly_forecast, temperature_at


class Predictor:
    def __init__(self, model_path: Path = MODEL_PATH):
        self.model_path = model_path
        self.model = joblib.load(model_path)
        self.meta = self._load_meta()

    @staticmethod
    def _load_meta() -> Dict[str, Any]:
        if MODEL_META_PATH.exists():
            with open(MODEL_META_PATH, encoding="utf-8") as f:
                return json.load(f)
        return {}

    def predict_one(
        self,
        hour: int,
        dayofweek: int,
        prev_demand: float,
        is_weekend: int,
        temperature: float,
    ) -> float:
        features = pd.DataFrame(
            [[hour, dayofweek, prev_demand, is_weekend, temperature]],
            columns=FEATURE_COLUMNS,
        )
        return float(self.model.predict(features)[0])

    def predict_now(self, prev_demand: float) -> Dict[str, Any]:
        now = datetime.now()
        hour = now.hour
        dayofweek = now.weekday()
        is_weekend = int(dayofweek >= 5)
        weather = get_current_temperature()
        predicted = round(
            self.predict_one(hour, dayofweek, prev_demand, is_weekend, weather), 2
        )
        return {
            "predicted_demand": predicted,
            "hour": hour,
            "day_of_week": dayofweek,
            "is_weekend": bool(is_weekend),
            "weather_temp_C": weather,
            "prev_demand": prev_demand,
        }

    def predict_horizon(
        self,
        prev_demand: float,
        hours: int = 6,
        start: Optional[datetime] = None,
    ) -> List[Dict[str, Any]]:
        """Multi-step forecast using model + live weather forecast."""
        start = start or datetime.now()
        hours = max(1, min(hours, 48))
        weather_forecast = get_hourly_forecast(hours + 1)

        forecasts: List[Dict[str, Any]] = []
        current_demand = prev_demand

        for step in range(1, hours + 1):
            target = start + timedelta(hours=step)
            hour = target.hour
            dayofweek = target.weekday()
            is_weekend = int(dayofweek >= 5)
            temp = temperature_at(weather_forecast, target)
            predicted = round(
                self.predict_one(hour, dayofweek, current_demand, is_weekend, temp), 2
            )
            forecasts.append({
                "step": step,
                "timestamp": target.isoformat(),
                "hour": hour,
                "day_of_week": dayofweek,
                "is_weekend": bool(is_weekend),
                "weather_temp_C": round(temp, 1),
                "prev_demand": round(current_demand, 2),
                "predicted_demand": predicted,
            })
            current_demand = predicted

        return forecasts

    def model_info(self) -> Dict[str, Any]:
        importances = getattr(self.model, "feature_importances_", None)
        feature_importance = {}
        if importances is not None:
            for name, score in zip(FEATURE_COLUMNS, importances):
                feature_importance[name] = round(float(score), 4)

        return {
            "model_type": type(self.model).__name__,
            "features": FEATURE_COLUMNS,
            "feature_importance": feature_importance,
            "training_mae": self.meta.get("mae"),
            "trained_at": self.meta.get("trained_at"),
            "train_rows": self.meta.get("train_rows"),
            "weather_source": self.meta.get("weather_source", "open-meteo"),
        }
