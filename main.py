"""Entry point: `python main.py` from the project folder."""

from __future__ import annotations

import sys

from PyQt6.QtWidgets import QApplication, QDialog, QMessageBox

from inventory_app.database import default_db_path, get_connection, init_db
from inventory_app.login_dialog import LoginDialog
from inventory_app.main_window import MainWindow
from inventory_app.ui_theme import apply_theme


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Shop Inventory")
    apply_theme(app)

    db_path = default_db_path()
    conn = get_connection(db_path)
    try:
        init_db(conn)
    except OSError as e:
        QMessageBox.critical(None, "Database", f"Could not init DB at {db_path}:\n{e}")
        return 1

    dlg = LoginDialog(conn)
    if dlg.exec() != QDialog.DialogCode.Accepted or dlg.user is None:
        return 0

    win = MainWindow(conn, dlg.user)
    win.show()
    code = app.exec()
    conn.close()
    return int(code)


if __name__ == "__main__":
    raise SystemExit(main())
