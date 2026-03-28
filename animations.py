"""Lightweight fade and stagger animations for widgets."""

from __future__ import annotations

from PyQt6.QtCore import QEasingCurve, QPropertyAnimation, QTimer
from PyQt6.QtWidgets import QGraphicsOpacityEffect, QWidget


def fade_in(widget: QWidget, duration_ms: int = 420) -> None:
    effect = QGraphicsOpacityEffect(widget)
    widget.setGraphicsEffect(effect)
    anim = QPropertyAnimation(effect, b"opacity", widget)
    anim.setDuration(duration_ms)
    anim.setStartValue(0.0)
    anim.setEndValue(1.0)
    anim.setEasingCurve(QEasingCurve.Type.OutCubic)
    anim.start(QPropertyAnimation.DeletionPolicy.DeleteWhenStopped)


def stagger_fade_widgets(widgets: list[QWidget], stagger_ms: int = 55, fade_ms: int = 360) -> None:
    for i, w in enumerate(widgets):
        if w is None:
            continue

        def start(_w: QWidget = w) -> None:
            fade_in(_w, fade_ms)

        QTimer.singleShot(i * stagger_ms, start)
