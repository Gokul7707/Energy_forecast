"""Validate icon keys used by the Streamlit app."""
import re
from pathlib import Path

from ui_icons import MS_ICONS

APP = Path(__file__).resolve().parent / "app.py"
USED = set(re.findall(r'icon\(\s*"([a-z_]+)"', APP.read_text(encoding="utf-8")))
USED |= set(re.findall(r'heading\(\s*"[^"]+",\s*"([a-z_]+)"', APP.read_text(encoding="utf-8")))
USED |= set(re.findall(r'sidebar_heading\(\s*"[^"]+",\s*"([a-z_]+)"', APP.read_text(encoding="utf-8")))
USED |= set(re.findall(r'alert_html\(\s*"[^"]+",\s*"([a-z_]+)"', APP.read_text(encoding="utf-8")))

missing = sorted(USED - MS_ICONS.keys())
if missing:
    raise SystemExit(f"Missing icon keys in MS_ICONS: {missing}")
print(f"OK: {len(USED)} icon keys validated")
