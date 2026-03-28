"""Login window with styled layout and entrance animation."""

from __future__ import annotations

import sqlite3

from PyQt6.QtCore import QEasingCurve, QPropertyAnimation, QTimer
from PyQt6.QtGui import QColor, QGraphicsDropShadowEffect
from PyQt6.QtWidgets import (
    QDialog,
    QFormLayout,
    QFrame,
    QGraphicsOpacityEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from inventory_app import __version__
from inventory_app.auth import verify_password


class LoginDialog(QDialog):
    def __init__(self, conn: sqlite3.Connection, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.conn = conn
        self.user: sqlite3.Row | None = None
        self.setWindowTitle("Sign in")
        self.setMinimumSize(420, 520)
        self.setModal(True)

        shell = QWidget()
        drop = QGraphicsDropShadowEffect(shell)
        drop.setBlurRadius(52)
        drop.setOffset(0, 20)
        drop.setColor(QColor(79, 70, 229, 70))
        shell.setGraphicsEffect(drop)

        card = QFrame()
        card.setObjectName("LoginCard")

        hero = QFrame()
        hero.setObjectName("LoginHero")
        bl = QVBoxLayout(hero)
        bl.setContentsMargins(22, 22, 22, 22)
        brand = QLabel("Shop Inventory")
        brand.setObjectName("LoginBrand")
        tag = QLabel(f"Retail desk • v{__version__}")
        tag.setObjectName("LoginTagline")
        tag.setWordWrap(True)
        bl.addWidget(brand)
        bl.addWidget(tag)
        bl.addStretch()

        self._user_edit = QLineEdit()
        self._user_edit.setPlaceholderText("Username")
        self._user_edit.setClearButtonEnabled(True)
        self._pass_edit = QLineEdit()
        self._pass_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self._pass_edit.setPlaceholderText("Password")
        self._pass_edit.returnPressed.connect(self._try_login)

        form = QFormLayout()
        form.setVerticalSpacing(14)
        form.setHorizontalSpacing(12)
        form.addRow("Username", self._user_edit)
        form.addRow("Password", self._pass_edit)

        sign_in = QPushButton("Sign in")
        sign_in.setDefault(True)
        sign_in.clicked.connect(self._try_login)
        cancel = QPushButton("Quit")
        cancel.setObjectName("Secondary")
        cancel.clicked.connect(self.reject)

        buttons = QHBoxLayout()
        buttons.addStretch()
        buttons.addWidget(cancel)
        buttons.addWidget(sign_in)

        inner = QVBoxLayout(card)
        inner.setContentsMargins(0, 0, 0, 0)
        inner.setSpacing(0)
        inner.addWidget(hero)
        body = QVBoxLayout()
        body.setContentsMargins(24, 22, 24, 22)
        body.setSpacing(12)
        hint = QLabel("Sign in with your shop account to open the workspace.")
        hint.setObjectName("Muted")
        hint.setWordWrap(True)
        body.addWidget(hint)
        body.addLayout(form)
        body.addLayout(buttons)
        wrap = QWidget()
        wrap.setLayout(body)
        inner.addWidget(wrap)

        shell_lay = QVBoxLayout(shell)
        shell_lay.setContentsMargins(0, 0, 0, 0)
        shell_lay.addWidget(card)

        root = QVBoxLayout(self)
        root.setContentsMargins(28, 28, 28, 28)
        root.addStretch()
        root.addWidget(shell)
        root.addStretch()

        self._animate_card = card

    def showEvent(self, event) -> None:  # type: ignore[no-untyped-def]
        super().showEvent(event)
        QTimer.singleShot(0, self._play_entrance)

    def _play_entrance(self) -> None:
        effect = QGraphicsOpacityEffect(self._animate_card)
        self._animate_card.setGraphicsEffect(effect)
        anim = QPropertyAnimation(effect, b"opacity", self._animate_card)
        anim.setDuration(520)
        anim.setStartValue(0.0)
        anim.setEndValue(1.0)
        anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        anim.start(QPropertyAnimation.DeletionPolicy.DeleteWhenStopped)

    def _try_login(self) -> None:
        username = self._user_edit.text().strip()
        password = self._pass_edit.text()
        if not username or not password:
            QMessageBox.warning(self, "Login", "Enter username and password.")
            return
        row = self.conn.execute(
            """
            SELECT * FROM users
            WHERE lower(username) = lower(?) AND is_active = 1
            """,
            (username,),
        ).fetchone()
        if not row or not verify_password(password, row["salt"], row["password_hash"]):
            QMessageBox.warning(self, "Login", "Invalid username or password.")
            return
        self.user = row
        self.accept()
