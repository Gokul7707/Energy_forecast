import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import json
from datetime import datetime, timezone

import joblib
import lightgbm as lgb
import pandas as pd
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

from config import FEATURE_COLUMNS
from paths import DATA_PATH, MODEL_DIR, MODEL_META_PATH, MODEL_PATH
from services.weather import load_weather_for_training

print("Loading demand data ...")
df = pd.read_csv(DATA_PATH, parse_dates=["Datetime"], index_col="Datetime")
df = df.resample("h").mean().ffill()

df["hour"] = df.index.hour
df["dayofweek"] = df.index.dayofweek
df["prev_demand"] = df["PJME_MW"].shift(1)
df["is_weekend"] = (df.index.dayofweek >= 5).astype(int)

print("Loading historical weather ...")
df["temperature"] = load_weather_for_training(df.index)

df = df.dropna()
print(f"Training rows: {len(df)}")

X = df[FEATURE_COLUMNS]
y = df["PJME_MW"]

X_train, X_test, y_train, y_test = train_test_split(X, y, shuffle=False, test_size=0.2)

model = lgb.LGBMRegressor(random_state=42, verbose=-1, n_estimators=300)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
mae = float(mean_absolute_error(y_test, y_pred))
print(f"Test MAE: {mae:.2f} MW")

MODEL_DIR.mkdir(parents=True, exist_ok=True)
joblib.dump(model, MODEL_PATH)

meta = {
    "mae": round(mae, 2),
    "trained_at": datetime.now(timezone.utc).isoformat(),
    "train_rows": len(X_train),
    "test_rows": len(X_test),
    "weather_source": "open-meteo-archive",
    "features": FEATURE_COLUMNS,
    "feature_importance": {
        name: round(float(score), 4)
        for name, score in zip(FEATURE_COLUMNS, model.feature_importances_)
    },
}
with open(MODEL_META_PATH, "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=2)

print(f"Model saved -> {MODEL_PATH}")
print(f"Metadata saved -> {MODEL_META_PATH}")
