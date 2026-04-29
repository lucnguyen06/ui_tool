import os
import subprocess
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QHBoxLayout, QPushButton, QTextEdit, QGridLayout, QListWidget, QListWidgetItem, QAbstractItemView
from PyQt6.QtGui import QFont, QColor, QTextCharFormat, QPixmap
from PyQt6.QtCore import Qt, QThread, pyqtSignal

ACCENT = "#ff7c1f"
GREEN = "#00d4aa"
RED = "#ff4d4d"
BLUE = "#4d8af0"
WARN = "#ffc542"
CARD = "#232323"
CARD2 = "#282828"
BORDER = "#2e2e2e"
TEXT = "#d0d0d0"
TEXT2 = "#888888"
TEXT3 = "#555555"


def _card(parent=None):
    f = QFrame(parent)
    f.setStyleSheet(f"background: {CARD}; border: 1px solid {BORDER}; border-radius: 6px;")
    return f


def _section_title(text, color=TEXT3):
    lbl = QLabel(text)
    lbl.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
    lbl.setStyleSheet(f"color: {color}; letter-spacing: 1px; background: transparent; border: none;")
    lbl.setFixedHeight(18)
    return lbl


def _btn_primary(text, color=GREEN):
    b = QPushButton(text)
    b.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setFixedHeight(36)
    b.setStyleSheet(f"""
        QPushButton {{ background: {color}; color: white; border: none; border-radius: 6px; font-weight: bold; }}
        QPushButton:hover {{ opacity: 0.88; }}
    """)
    return b


def _btn_secondary(text):
    b = QPushButton(text)
    b.setFont(QFont("Segoe UI", 11))
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setFixedHeight(30)
    b.setStyleSheet(f"""
        QPushButton {{ background: {CARD2}; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 5px; }}
        QPushButton:hover {{ background: #2e2e2e; color: {TEXT}; }}
    """)
    return b


class DriverPage(QWidget):
    def __init__(self):
        super().__init__()
        self._build_ui()

    def _build_ui(self):
        main = QVBoxLayout(self)
        main.setContentsMargins(16, 16, 16, 16)
        main.setSpacing(14)

        # PAGE HEADER
        hdr_card = _card()
        hdr_lay = QHBoxLayout(hdr_card)
        hdr_lay.setContentsMargins(16, 14, 16, 14)
        hdr_lay.setSpacing(14)
        hdr_lay.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        logo_lbl = QLabel()
        logo_lbl.setFixedSize(48, 48)
        logo_lbl.setPixmap(QPixmap(os.path.join(os.path.dirname(__file__), "..", "lib", "Image", "wrench.png")).scaled(48, 48, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_lbl.setStyleSheet("background: transparent; border: none;")

        txt_lay = QVBoxLayout()
        txt_lay.setSpacing(4)
        title_lbl = QLabel("Driver")
        title_lbl.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        desc_lbl = QLabel("Cài đặt và quản lý driver cho thiết bị Android")
        desc_lbl.setFont(QFont("Segoe UI", 10))
        desc_lbl.setStyleSheet(f"color: {TEXT2}; background: transparent; border: none;")
        txt_lay.addWidget(title_lbl)
        txt_lay.addWidget(desc_lbl)

        hdr_lay.addWidget(logo_lbl)
        hdr_lay.addLayout(txt_lay)
        hdr_lay.addStretch()
        main.addWidget(hdr_card)

        grid = QGridLayout()
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(12)

        left = QVBoxLayout()
        left.setSpacing(12)

        status_card = _card()
        sl = QVBoxLayout(status_card)
        sl.setContentsMargins(14, 12, 14, 12)
        sl.setSpacing(6)
        sl.addWidget(_section_title("DRIVER STATUS"))
        for name, status_text, color in [("Android Boot", "Not installed", RED), ("Qualcomm QDLoader", "Not installed", RED), ("ADB Driver", "Installed", GREEN)]:
            row = QHBoxLayout()
            dot = QLabel("●")
            dot.setFont(QFont("Segoe UI", 8))
            dot.setStyleSheet(f"color: {color};")
            n = QLabel(name)
            n.setFont(QFont("Segoe UI", 11))
            n.setStyleSheet(f"color: {TEXT};")
            s = QLabel(status_text)
            s.setFont(QFont("Segoe UI", 10))
            s.setStyleSheet(f"color: {color};")
            row.addWidget(dot)
            row.addWidget(n)
            row.addWidget(s)
            row.addStretch()
            sl.addLayout(row)
        left.addWidget(status_card)
        left.addStretch()

        right = QVBoxLayout()
        right.setSpacing(12)

        act_card = _card()
        al = QVBoxLayout(act_card)
        al.setContentsMargins(14, 12, 14, 12)
        al.setSpacing(8)
        al.addWidget(_section_title("SELECT DRIVER"))

        self._driver_list = QListWidget()
        self._driver_list.setSpacing(4)
        self._driver_list.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self._driver_list.setItemDelegate(None)
        self._driver_list.setStyleSheet(f"""
            QListWidget {{
                background: #181818;
                border: 1px solid {BORDER};
                border-radius: 5px;
                outline: none;
                padding: 4px;
            }}
            QListWidget::item {{
                padding: 6px 8px;
                border-radius: 4px;
                color: {TEXT};
            }}
            QListWidget::item:selected {{
                background: {ACCENT};
                color: white;
            }}
            QListWidget::item:hover {{
                background: #2a2a2a;
            }}
        """)

        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        driver_items = [
            ("Qualcomm QDLoader (EDL + MTK)", os.path.join(base, "lib", "QualcommDrv", "Driver_Setup_V4.0.1.6.exe")),
        ]
        self._driver_map = []
        for label, path in driver_items:
            exists = "✓" if os.path.exists(path) else "✗"
            item = QListWidgetItem(f"{exists}  {label}")
            item.setFont(QFont("Segoe UI", 10))
            self._driver_list.addItem(item)
            self._driver_map.append(path)
        if self._driver_list.count() > 0:
            self._driver_list.setCurrentRow(0)
        al.addWidget(self._driver_list)

        self._install_btn = _btn_primary("Install Driver", GREEN)
        self._install_btn.clicked.connect(self._on_install)
        al.addWidget(self._install_btn)
        right.addWidget(act_card)

        log_card = _card()
        ll = QVBoxLayout(log_card)
        ll.setContentsMargins(14, 12, 14, 12)
        ll.setSpacing(8)
        lh = QHBoxLayout()
        lh.addWidget(_section_title("LOG"))
        lh.addStretch()
        clr = _btn_secondary("Clear")
        clr.setFixedSize(46, 22)
        clr.clicked.connect(self._clear_log)
        lh.addWidget(clr)
        ll.addLayout(lh)
        self._log_edit = QTextEdit()
        self._log_edit.setFont(QFont("Consolas", 9))
        self._log_edit.setReadOnly(True)
        self._log_edit.setStyleSheet(f"QTextEdit {{ background: #181818; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 5px; padding: 6px; }}")
        ll.addWidget(self._log_edit)
        right.addWidget(log_card)

        grid.addLayout(left, 0, 0)
        grid.addLayout(right, 0, 1)
        main.addLayout(grid)

    def _log(self, msg, level="info"):
        colors = {"info": TEXT2, "success": GREEN, "warning": WARN, "error": RED, "system": BLUE}
        color = colors.get(level, TEXT2)
        import datetime
        t = datetime.datetime.now().strftime("%H:%M:%S")
        fmt = QTextCharFormat()
        fmt.setForeground(QColor(color))
        cursor = self._log_edit.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        cursor.insertText(f"[{t}] ", fmt)
        cursor.insertText(msg + "\n", fmt)
        self._log_edit.setTextCursor(cursor)
        self._log_edit.ensureCursorVisible()

    def _clear_log(self):
        self._log_edit.clear()

    def _on_install(self):
        idx = self._driver_list.currentRow()
        if idx < 0:
            self._log("No driver selected.", "warning")
            return
        path = self._driver_map[idx]
        if not os.path.exists(path):
            self._log(f"Driver file not found: {path}", "error")
            return
        self._log(f"Installing: {self._driver_list.currentItem().text().split('  ', 1)[-1]}...", "info")
        self._install_btn.setEnabled(False)
        self._thread = _InstallThread(path, self._install_btn)
        self._thread.finished.connect(lambda: self._log("Driver installed successfully.", "success"))
        self._thread.start()


class _InstallThread(QThread):
    def __init__(self, exe_path, btn=None):
        super().__init__()
        self._exe = exe_path
        self._btn = btn

    def run(self):
        import ctypes, sys
        def is_admin():
            try:
                return ctypes.windll.shell32.IsUserAnAdmin()
            except:
                return False

        if not is_admin():
            ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable,
                f'"{self._exe}" /F /SA /SW', None, 1)
        else:
            subprocess.run(
                [self._exe, "/F", "/SA", "/SW"],
                capture_output=True
            )
        if self._btn:
            self._btn.setEnabled(True)
