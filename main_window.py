"""Main application shell."""

from __future__ import annotations

import sqlite3

from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QMenuBar,
    QMessageBox,
    QStatusBar,
    QTabWidget,
    QWidget,
)

from inventory_app import __version__
from inventory_app.animations import fade_in
from inventory_app.pages.customers import CustomersPage
from inventory_app.pages.dashboard import DashboardPage
from inventory_app.pages.products import ProductsPage
from inventory_app.pages.purchases import PurchasesPage
from inventory_app.pages.reports import ReportsPage
from inventory_app.pages.sales import SalesPage
from inventory_app.pages.services import ServicesPage
from inventory_app.pages.settings_page import SettingsPage
from inventory_app.pages.suppliers import SuppliersPage
from inventory_app.pages.users import UsersPage


class MainWindow(QMainWindow):
    def __init__(self, conn: sqlite3.Connection, user: sqlite3.Row) -> None:
        super().__init__()
        self.conn = conn
        self.user = user
        self.setMinimumSize(1080, 680)
        self._apply_title()

        shell = QWidget()
        shell.setObjectName("ContentShell")
        outer = QVBoxLayout(shell)
        outer.setContentsMargins(10, 10, 10, 10)
        tabs = QTabWidget()
        tabs.setTabPosition(QTabWidget.TabPosition.West)
        tabs.setUsesScrollButtons(True)
        outer.addWidget(tabs)

        self.dashboard = DashboardPage(conn)
        tabs.addTab(self.dashboard, "  Dashboard")
        tabs.addTab(ProductsPage(conn), "  Products")
        tabs.addTab(ServicesPage(conn), "  Services")
        tabs.addTab(SalesPage(conn, int(user["id"])), "  Sales")
        tabs.addTab(PurchasesPage(conn, int(user["id"])), "  Purchases")
        tabs.addTab(CustomersPage(conn), "  Customers")
        tabs.addTab(SuppliersPage(conn), "  Suppliers")
        tabs.addTab(ReportsPage(conn), "  Reports")
        tabs.addTab(SettingsPage(conn), "  Settings")

        if (user["role"] or "").lower() == "admin":
            tabs.addTab(UsersPage(conn, int(user["id"])), "  Users")

        self._tabs = tabs
        self.setCentralWidget(shell)
        tabs.currentChanged.connect(self._on_tab)

        bar = QMenuBar(self)
        file_m = bar.addMenu("File")
        act_quit = QAction("Exit", self)
        act_quit.triggered.connect(QApplication.quit)
        file_m.addAction(act_quit)
        help_m = bar.addMenu("Help")
        act_about = QAction("About", self)
        act_about.triggered.connect(self._about)
        help_m.addAction(act_about)
        self.setMenuBar(bar)

        status = QStatusBar(self)
        disp = user["full_name"] or user["username"]
        role = user["role"] or ""
        status.addPermanentWidget(QLabel(f" Signed in as {disp} ({role}) "))
        self.setStatusBar(status)

    def _apply_title(self) -> None:
        row = self.conn.execute(
            "SELECT value FROM settings WHERE key = ?", ("company_name",)
        ).fetchone()
        name = row["value"] if row else "Shop"
        self.setWindowTitle(f"{name} — Inventory")

    def showEvent(self, event) -> None:  # type: ignore[no-untyped-def]
        super().showEvent(event)
        cw = self.centralWidget()
        if cw is not None:
            QTimer.singleShot(0, lambda c=cw: fade_in(c, 380))

    def _on_tab(self, index: int) -> None:
        page = self._tabs.widget(index)
        if page is self.dashboard and hasattr(self.dashboard, "refresh"):
            self.dashboard.refresh()  # type: ignore[attr-defined]

    def _about(self) -> None:
        QMessageBox.information(
            self,
            "About",
            f"Shop Inventory {__version__}\n"
            "Desktop retail suite — Python, PyQt6, and SQLite.",
        )
