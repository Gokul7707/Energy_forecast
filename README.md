# Energy Demand Forecast

Full-stack electricity demand forecasting for PJM East using LightGBM, FastAPI, and Streamlit.

## Architecture

```
Streamlit UI  ──HTTP──▶  FastAPI API  ──▶  LightGBM model
                              │
                              ├── Open-Meteo (live + forecast weather)
                              └── PJME hourly demand dataset
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r api/requirements.txt
```

## Train the model (uses real historical weather)

First run downloads ~16 years of hourly weather from Open-Meteo and caches it to `model/weather_hourly.csv` (one-time, a few minutes):

```powershell
python model/train_model.py
```

## Deploy for portfolio (live demo)

**Do not use Vercel** — it cannot run Streamlit/FastAPI and will show 404.

| Platform | Best for | Setup |
|----------|----------|--------|
| [Streamlit Cloud](https://share.streamlit.io) | Single demo URL | See [DEPLOY.md](DEPLOY.md) Option A |
| [Render](https://render.com) | API + dashboard | See [DEPLOY.md](DEPLOY.md) Option B |

Full step-by-step instructions: **[DEPLOY.md](DEPLOY.md)**

## Local run

**Option A — single command:**

```powershell
python run.py
```

**Option B — two terminals:**

```powershell
# Terminal 1
uvicorn api.main:app --reload --port 8000

# Terminal 2
streamlit run streamlit_app/app.py
```

- Dashboard: http://localhost:8501  
- API docs: http://127.0.0.1:8000/docs  

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET | `/latest-demand` | Latest demand from dataset |
| GET | `/demand/recent?hours=24` | Recent demand history + stats |
| GET | `/weather/current` | Live temperature |
| GET | `/model/info` | Model metadata + feature importance |
| GET | `/forecast?hours=6` | Multi-hour forecast (model + weather) |
| POST | `/predict` | Next-hour prediction |

## Automated predictions

```powershell
python auto_predict.py
```

## Configuration

Copy `.env.example` to `.env` and adjust if needed. All services read `API_BASE_URL`, `WEATHER_LAT`, `WEATHER_LON`, etc.
