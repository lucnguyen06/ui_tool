from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame, QTextEdit, QGridLayout
)
from PyQt6.QtGui import QFont, QColor, QTextCharFormat, QPixmap
from PyQt6.QtCore import Qt, QTimer
import os

WARN = "#ffc542"
GREEN = "#00d4aa"
RED = "#ff4d4d"
BLUE = "#4d8af0"
CYAN = "#00BCD4"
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


def _btn_primary(text, color=WARN):
    b = QPushButton(text)
    b.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setFixedHeight(36)
    b.setStyleSheet(f"""
        QPushButton {{ background: {color}; color: #1a1a1a; border: none; border-radius: 6px; font-weight: bold; }}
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


class FrpPage(QWidget):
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
        logo_lbl.setPixmap(QPixmap(os.path.join(os.path.dirname(__file__), "..", "lib", "Image", "lock.png")).scaled(48, 48, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_lbl.setStyleSheet("background: transparent; border: none;")

        txt_lay = QVBoxLayout()
        txt_lay.setSpacing(4)
        title_lbl = QLabel("Bypass FRP")
        title_lbl.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        desc_lbl = QLabel("Bypass Factory Reset Protection trên thiết bị Xiaomi")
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

        warn_card = _card()
        warn_card.setStyleSheet(f"background: rgba(255,197,66,0.07); border: 1px solid rgba(255,197,66,0.2); border-radius: 6px;")
        wl = QVBoxLayout(warn_card)
        wl.setContentsMargins(14, 12, 14, 12)
        wl.setSpacing(6)
        wl.addWidget(_section_title("WARNING", WARN))
        for text in ["⚠  Use only on your own device.", "⚠  For when you forget your own Google account."]:
            lbl = QLabel(text)
            lbl.setFont(QFont("Segoe UI", 11))
            lbl.setStyleSheet(f"color: {WARN};")
            lbl.setWordWrap(True)
            wl.addWidget(lbl)
        left.addWidget(warn_card)

        dev_card = _card()
        dev_lay = QVBoxLayout(dev_card)
        dev_lay.setContentsMargins(14, 12, 14, 12)
        dev_lay.setSpacing(8)
        dev_lay.addWidget(_section_title("DEVICE"))
        dev_row = QHBoxLayout()
        icon = QLabel("🔑")
        icon.setFont(QFont("Segoe UI Emoji", 24))
        icon.setStyleSheet("background: transparent; border: none;")
        dev_row.addWidget(icon)
        dev_info = QVBoxLayout()
        status = QLabel("No Device")
        status.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        status.setStyleSheet(f"color: {RED};")
        mode = QLabel("Mode: Fastboot / ADB")
        mode.setFont(QFont("Segoe UI", 10))
        mode.setStyleSheet(f"color: {TEXT2};")
        dev_info.addWidget(status)
        dev_info.addWidget(mode)
        dev_info.addStretch()
        dev_row.addLayout(dev_info)
        dev_row.addStretch()
        ref = _btn_secondary("Refresh")
        dev_row.addWidget(ref)
        dev_lay.addLayout(dev_row)
        left.addWidget(dev_card)

        info_card = _card()
        il = QVBoxLayout(info_card)
        il.setContentsMargins(14, 12, 14, 12)
        il.setSpacing(6)
        il.addWidget(_section_title("INFO"))
        for label_text, value_text in [("Mode", "Fastboot / ADB / EDL"), ("Data", "No data loss"), ("Android", "5.0 - 14")]:
            row = QHBoxLayout()
            l = QLabel(label_text)
            l.setFont(QFont("Segoe UI", 11))
            l.setStyleSheet(f"color: {TEXT2};")
            v = QLabel(value_text)
            v.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            v.setStyleSheet(f"color: {TEXT};")
            v.setAlignment(Qt.AlignmentFlag.AlignRight)
            row.addWidget(l)
            row.addWidget(v)
            il.addLayout(row)
        left.addWidget(info_card)
        left.addStretch()

        right = QVBoxLayout()
        right.setSpacing(12)

        method_card = _card()
        ml = QVBoxLayout(method_card)
        ml.setContentsMargins(14, 12, 14, 12)
        ml.setSpacing(8)
        ml.addWidget(_section_title("METHODS"))
        for num, name, desc, col in [("1", "Fastboot", "FRP reset via fastboot", BLUE), ("2", "ADB", "Send bypass via ADB", GREEN), ("3", "EDL", "Via EDL auth token", WARN)]:
            row = QHBoxLayout()
            n = QLabel(num)
            n.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
            n.setFixedSize(22, 22)
            n.setAlignment(Qt.AlignmentFlag.AlignCenter)
            n.setStyleSheet(f"background: {col}; color: #1a1a1a; border-radius: 11px;")
            nm = QLabel(name)
            nm.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
            nm.setStyleSheet(f"color: {TEXT};")
            ds = QLabel(desc)
            ds.setFont(QFont("Segoe UI", 10))
            ds.setStyleSheet(f"color: {TEXT2};")
            ds.setAlignment(Qt.AlignmentFlag.AlignRight)
            row.addWidget(n)
            row.addWidget(nm)
            row.addWidget(ds)
            ml.addLayout(row)
        right.addWidget(method_card)

        self._bypass_btn = _btn_primary("BYPASS FRP", WARN)
        self._bypass_btn.clicked.connect(self._on_bypass)
        right.addWidget(self._bypass_btn)

        self._status_lbl = QLabel("Ready")
        self._status_lbl.setFont(QFont("Segoe UI", 10))
        self._status_lbl.setStyleSheet(f"color: {TEXT2};")
        right.addWidget(self._status_lbl)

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

    def _on_bypass(self):
        self._bypass_btn.setEnabled(False)
        self._status_lbl.setText("Connecting...")
        self._log("═══════════════════════════════════", "system")
        self._log("Starting FRP Bypass...", "system")
        QTimer.singleShot(1000, self._step2)

    def _step2(self):
        self._log("Sending FRP bypass commands...", "info")
        QTimer.singleShot(1000, self._step3)

    def _step3(self):
        self._status_lbl.setText("Requires backend connection.")
        self._status_lbl.setStyleSheet(f"color: {WARN};")
        self._log("FRP Bypass requires backend to send actual ADB/Fastboot commands.", "info")
        self._log("Connect device and retry.", "warning")
        self._bypass_btn.setEnabled(True)
