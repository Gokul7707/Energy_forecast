# Live deployment guide

## Why Vercel shows 404

**Vercel does not run this project.** It is built for static sites and serverless functions, not long-running Python apps like:

- **Streamlit** (dashboard)
- **FastAPI + LightGBM** (API + ML model)

That is why `energyforecast-seven.vercel.app` returns **404 NOT_FOUND**.

Use **Render** or **Streamlit Community Cloud** instead.

---

## Option A — Streamlit Cloud (easiest, one URL for portfolio)

Best for a single live demo link on your resume.

### Steps

1. Push this repo to GitHub (include `model/lgb_model.joblib` and `model/PJME_hourly.csv`).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**:
   - **Repository:** `Gokul7707/Energy_forecast`
   - **Branch:** `main`
   - **Main file path:** `streamlit_app/app.py`
4. Open **Advanced settings** → **Secrets** and add:

   ```toml
   USE_DIRECT_MODEL = "true"
   ```

5. Click **Deploy**. Wait 3–5 minutes.

Your live URL will look like: `https://your-app-name.streamlit.app`

Put that URL in your portfolio.

---

## Option B — Render (full stack: API + dashboard)

Best if you want both API docs and dashboard as separate services.

### Steps

1. Push the latest code to GitHub (must include `render.yaml`).
2. Go to [render.com](https://render.com) → sign up with GitHub.
3. Click **New** → **Blueprint** → connect `Energy_forecast` repo.
4. Render reads `render.yaml` and creates two services:
   - `energy-forecast-api` → `https://energy-forecast-api.onrender.com`
   - `energy-forecast-dashboard` → `https://energy-forecast-dashboard.onrender.com`
5. Wait for both to deploy (first build ~5–10 min).

**Portfolio links:**
- Dashboard: `https://energy-forecast-dashboard.onrender.com`
- API docs: `https://energy-forecast-api.onrender.com/docs`

> Free tier services sleep after ~15 min idle. First load may take 30–60 seconds.

---

## What to do with Vercel

Delete or ignore the Vercel project — it cannot host this stack. Remove the Vercel link from your portfolio and replace it with your Streamlit or Render URL.

---

## Required files in GitHub (check before deploy)

| File | Required |
|------|----------|
| `requirements.txt` | Yes |
| `runtime.txt` | Yes |
| `render.yaml` | Yes (Render only) |
| `model/lgb_model.joblib` | Yes |
| `model/PJME_hourly.csv` | Yes |
| `streamlit_app/app.py` | Yes |
| `.venv/` | **No** — do not commit |

---

## Local run (unchanged)

```powershell
cd d:\PROJECTS\energy-forecast
.\.venv\Scripts\Activate.ps1
python run.py
```
