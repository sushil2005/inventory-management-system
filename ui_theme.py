"""Global Qt stylesheet and typography for a modern shop UI."""

from __future__ import annotations

from PyQt6.QtGui import QFont, QFontInfo
from PyQt6.QtWidgets import QApplication

APP_STYLESHEET = """
/* ---- Surfaces ---- */
QMainWindow, QDialog {
    background-color: #eef2ff;
}
QWidget#ContentShell {
    background-color: #f8fafc;
    border-top-left-radius: 14px;
    border-bottom-left-radius: 14px;
}

/* ---- Typography helpers ---- */
QLabel#HeroTitle {
    color: #312e81;
    font-size: 26px;
    font-weight: 700;
    letter-spacing: -0.5px;
}
QLabel#HeroSubtitle {
    color: #64748b;
    font-size: 13px;
}
QLabel#PanelTitle {
    color: #0f172a;
    font-size: 18px;
    font-weight: 700;
}
QLabel#Muted {
    color: #64748b;
    font-size: 12px;
}

/* ---- Login card ---- */
QFrame#LoginCard {
    background-color: #ffffff;
    border-radius: 18px;
    border: 1px solid #e0e7ff;
}
QFrame#LoginHero {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #4f46e5, stop:1 #7c3aed);
    border-radius: 18px;
    min-height: 120px;
}
QLabel#LoginBrand {
    color: #ffffff;
    font-size: 22px;
    font-weight: 800;
    letter-spacing: -0.3px;
}
QLabel#LoginTagline {
    color: rgba(255,255,255,0.88);
    font-size: 13px;
}

/* ---- Buttons ---- */
QPushButton {
    background-color: #4f46e5;
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 600;
    min-height: 20px;
}
QPushButton:hover {
    background-color: #6366f1;
}
QPushButton:pressed {
    background-color: #4338ca;
}
QPushButton#Secondary {
    background-color: #e0e7ff;
    color: #3730a3;
}
QPushButton#Secondary:hover {
    background-color: #c7d2fe;
}
QPushButton#Secondary:pressed {
    background-color: #a5b4fc;
}
QPushButton#Ghost {
    background-color: transparent;
    color: #64748b;
    border: 1px solid #cbd5e1;
}
QPushButton#Ghost:hover {
    background-color: #f1f5f9;
    color: #334155;
}

/* ---- Inputs ---- */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QDateEdit, QDateTimeEdit {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    padding: 8px 12px;
    min-height: 20px;
    selection-background-color: #c7d2fe;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus,
QDateEdit:focus, QDateTimeEdit:focus {
    border: 2px solid #6366f1;
    padding: 7px 11px;
}
QComboBox::drop-down {
    border: none;
    width: 28px;
}
QComboBox QAbstractItemView {
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    selection-background-color: #e0e7ff;
    selection-color: #312e81;
    background: #ffffff;
    outline: 0;
}

QTextEdit {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    padding: 8px;
}

/* ---- Tab widget (west sidebar) ---- */
QTabWidget::pane {
    border: none;
    background: #f8fafc;
    border-top-left-radius: 14px;
    border-bottom-left-radius: 14px;
}
QTabWidget QWidget {
    background-color: #f8fafc;
}
QTabBar::tab {
    background: transparent;
    color: #a5b4fc;
    padding: 14px 20px;
    margin: 3px 0px 3px 8px;
    border-top-left-radius: 12px;
    border-bottom-left-radius: 12px;
    min-width: 150px;
    font-weight: 600;
    font-size: 13px;
}
QTabBar::tab:selected {
    background: #f8fafc;
    color: #4f46e5;
}
QTabBar::tab:hover:!selected {
    background: rgba(255,255,255,0.08);
    color: #e0e7ff;
}
QTabBar {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #312e81, stop:1 #1e1b4b);
    border-top-left-radius: 16px;
    border-bottom-left-radius: 16px;
    padding-top: 12px;
    padding-bottom: 12px;
}

/* ---- Tables ---- */
QTableWidget, QTableView {
    background-color: #ffffff;
    alternate-background-color: #f8fafc;
    gridline-color: #e2e8f0;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
}
QTableWidget::item:selected, QTableView::item:selected {
    background-color: #e0e7ff;
    color: #1e1b4b;
}
QHeaderView::section {
    background-color: #eef2ff;
    color: #3730a3;
    padding: 10px 8px;
    border: none;
    border-bottom: 2px solid #c7d2fe;
    font-weight: 700;
    font-size: 12px;
}

/* ---- Lists ---- */
QListWidget {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 6px;
}
QListWidget::item {
    padding: 10px;
    border-radius: 8px;
}
QListWidget::item:selected {
    background-color: #e0e7ff;
    color: #312e81;
}
QListWidget::item:hover:!selected {
    background-color: #f1f5f9;
}

/* ---- Dashboard metric cards ---- */
QFrame#MetricCard {
    background-color: #ffffff;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
}
QLabel#MetricCaption {
    color: #64748b;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.4px;
}
QLabel#MetricValue {
    color: #0f172a;
    font-size: 24px;
    font-weight: 800;
    letter-spacing: -0.5px;
}
QFrame#MetricCard[accent="sales"] QLabel#MetricValue { color: #059669; }
QFrame#MetricCard[accent="purchase"] QLabel#MetricValue { color: #d97706; }
QFrame#MetricCard[accent="stock"] QLabel#MetricValue { color: #dc2626; }
QFrame#MetricCard[accent="info"] QLabel#MetricValue { color: #4f46e5; }

/* ---- Menu & status ---- */
QMenuBar {
    background-color: #ffffff;
    border-bottom: 1px solid #e2e8f0;
    padding: 4px;
}
QMenuBar::item:selected {
    background: #e0e7ff;
    border-radius: 6px;
}
QMenu {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 6px;
}
QMenu::item:selected {
    background: #e0e7ff;
    border-radius: 6px;
}
QStatusBar {
    background: #ffffff;
    color: #475569;
    border-top: 1px solid #e2e8f0;
}
QStatusBar QLabel {
    padding: 2px 8px;
}

/* ---- Scroll bars ---- */
QScrollBar:vertical {
    background: #f1f5f9;
    width: 12px;
    margin: 0;
    border-radius: 6px;
}
QScrollBar::handle:vertical {
    background: #c7d2fe;
    min-height: 32px;
    border-radius: 6px;
}
QScrollBar::handle:vertical:hover {
    background: #a5b4fc;
}
QScrollBar:horizontal {
    background: #f1f5f9;
    height: 12px;
    margin: 0;
    border-radius: 6px;
}
QScrollBar::handle:horizontal {
    background: #c7d2fe;
    min-width: 32px;
    border-radius: 6px;
}

/* ---- Check boxes ---- */
QCheckBox {
    spacing: 8px;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 5px;
    border: 2px solid #94a3b8;
    background: #ffffff;
}
QCheckBox::indicator:checked {
    background: #4f46e5;
    border-color: #4f46e5;
}

/* ---- Form labels ---- */
QFormLayout QLabel {
    color: #475569;
    font-weight: 500;
}

/* ---- Dialog button box (fallback) ---- */
QDialogButtonBox QPushButton {
    min-width: 88px;
}
"""


def apply_theme(app: QApplication) -> None:
    font = QFont("Segoe UI", 10)
    if not QFontInfo(font).exactMatch():
        font = QFont("Arial", 10)
    font.setHintingPreference(QFont.HintingPreference.PreferFullHinting)
    app.setFont(font)
    app.setStyleSheet(APP_STYLESHEET)
