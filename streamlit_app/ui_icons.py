"""Professional Material Symbols Outlined icons (Google Fonts)."""
from __future__ import annotations

DEFAULT_COLOR = "#0078D4"
FALLBACK_GLYPH = "help_outline"

# Material Symbols Outlined names — line-style professional icons
MS_ICONS: dict[str, str] = {
    "trend": "trending_up",
    "chart": "bar_chart",
    "lightning": "bolt",
    "settings": "settings",
    "target": "track_changes",
    "refresh": "sync",
    "history": "history",
    "insights": "analytics",
    "forecast": "show_chart",
    "globe": "public",
    "energy": "electric_bolt",
    "cpu": "memory",
    "warning": "warning",
    "success": "check_circle",
    "error": "cancel",
    "info": "info",
    "trophy": "emoji_events",
    "lab": "science",
}

ALERT_COLORS: dict[str, str] = {
    "warning": "#FF8C00",
    "success": "#107C10",
    "error": "#D13438",
    "info": "#0078D4",
}


def icon(
    name: str,
    size: int = 20,
    margin_right: int = 8,
    color: str | None = None,
) -> str:
    color = color or DEFAULT_COLOR
    glyph = MS_ICONS.get(name, FALLBACK_GLYPH)
    return (
        f'<span class="ms-icon" aria-hidden="true" '
        f'style="font-size:{size}px;color:{color};margin-right:{margin_right}px;">'
        f'{glyph}</span>'
    )


def heading(
    text: str,
    icon_name: str,
    level: int = 3,
    icon_size: int = 22,
    color: str | None = None,
) -> str:
    return (
        f'<h{level} class="icon-heading">'
        f'{icon(icon_name, icon_size, color=color)}{text}'
        f'</h{level}>'
    )


def sidebar_heading(text: str, icon_name: str, icon_size: int = 20) -> str:
    return (
        f'<h2 class="icon-heading sidebar-icon-heading">'
        f'{icon(icon_name, icon_size, color="#00BCF2")}{text}'
        f'</h2>'
    )


def alert_html(kind: str, icon_name: str, message: str) -> str:
    color = ALERT_COLORS.get(kind, DEFAULT_COLOR)
    return f"""
    <div class="alert alert-{kind}">
        {icon(icon_name, 18, 10, color=color)}{message}
    </div>
    """
