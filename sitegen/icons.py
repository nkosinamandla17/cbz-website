"""Inline SVG icons: Lucide line icons, plus Simple Icons for social brands."""
from pathlib import Path

ICONS = Path(__file__).parent / "assets" / "icons"


def icon(name):
    return (ICONS / f"{name}.svg").read_text(encoding="utf-8").strip()
