"""Formatting helpers."""

from __future__ import annotations


def money(value: float | int | None) -> str:
    if value is None:
        return "0.00"
    return f"{float(value):,.2f}"


def safe_float(text: str, default: float = 0.0) -> float:
    t = (text or "").strip().replace(",", "")
    if not t:
        return default
    try:
        return float(t)
    except ValueError:
        return default
