"""Demand data access from PJME hourly CSV."""
from __future__ import annotations

from typing import Any, Dict

import pandas as pd

from paths import DATA_PATH


def load_demand_dataframe(resample: bool = True) -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, parse_dates=["Datetime"])
    df.sort_values("Datetime", inplace=True)
    df.set_index("Datetime", inplace=True)
    if resample:
        return df.resample("h").mean().ffill()
    return df


def get_latest_demand() -> Dict[str, Any]:
    df = pd.read_csv(DATA_PATH, parse_dates=["Datetime"])
    df.sort_values("Datetime", inplace=True)
    last_ts = df["Datetime"].iloc[-1]
    last_value = round(float(df["PJME_MW"].iloc[-1]), 2)
    return {
        "prev_demand": last_value,
        "timestamp": pd.Timestamp(last_ts).isoformat(),
        "source": "PJME_hourly.csv",
    }


def get_recent_demand(hours: int = 24) -> pd.DataFrame:
    df = load_demand_dataframe(resample=True)
    return df.tail(hours)


def get_demand_stats(hours: int = 24) -> Dict[str, float]:
    recent = get_recent_demand(hours)
    return {
        "avg_demand": round(float(recent["PJME_MW"].mean()), 2),
        "peak_demand": round(float(recent["PJME_MW"].max()), 2),
        "volatility": round(float(recent["PJME_MW"].std()), 2),
        "hours": len(recent),
    }
