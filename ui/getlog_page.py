from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame, QTextEdit, QGridLayout
)
from PyQt6.QtGui import QFont, QColor, QTextCharFormat, QPixmap
from PyQt6.QtCore import Qt
import os

ORANGE = "#ff7c1f"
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


def _btn_primary(text, color=ORANGE):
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


class GetLogPage(QWidget):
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
        logo_lbl.setPixmap(QPixmap(os.path.join(os.path.dirname(__file__), "..", "lib", "Image", "getlog.png")).scaled(48, 48, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_lbl.setStyleSheet("background: transparent; border: none;")

        txt_lay = QVBoxLayout()
        txt_lay.setSpacing(4)
        title_lbl = QLabel("Get Log")
        title_lbl.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        desc_lbl = QLabel("Thu thập log từ thiết bị Android")
        desc_lbl.setFont(QFont("Segoe UI", 10))
        desc_lbl.setStyleSheet(f"color: {TEXT2}; background: transparent; border: none;")
        txt_lay.addWidget(title_lbl)
        txt_lay.addWidget(desc_lbl)

        hdr_lay.addWidget(logo_lbl)
        hdr_lay.addLayout(txt_lay)
        hdr_lay.addStretch()
        main.addWidget(hdr_card)

        # Content
        grid = QGridLayout()
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(12)

        left = QVBoxLayout()
        left.setSpacing(12)

        # Get log options
        options_card = _card()
        options_lay = QVBoxLayout(options_card)
        options_lay.setContentsMargins(14, 12, 14, 12)
        options_lay.setSpacing(10)
        options_lay.addWidget(_section_title("TÙY CHỌN"))

        for opt in ["Logcat", "Dmesg", "Kmsg", "Last Logcat"]:
            btn = _btn_secondary(opt)
            options_lay.addWidget(btn)
        left.addWidget(options_card)

        # Action buttons
        action_card = _card()
        action_lay = QVBoxLayout(action_card)
        action_lay.setContentsMargins(14, 12, 14, 12)
        action_lay.setSpacing(10)
        action_lay.addWidget(_section_title("HÀNH ĐỘNG"))
        action_lay.addWidget(_btn_primary("Thu Thập Tất Cả Log", GREEN))
        action_lay.addWidget(_btn_secondary("Xóa Log"))
        left.addWidget(action_card)

        # Log display
        log_card = _card()
        log_lay = QVBoxLayout(log_card)
        log_lay.setContentsMargins(14, 12, 14, 12)
        log_lay.setSpacing(10)
        log_lay.addWidget(_section_title("LOG OUTPUT"))
        self._log_edit = QTextEdit()
        self._log_edit.setFont(QFont("Consolas", 9))
        self._log_edit.setReadOnly(True)
        self._log_edit.setMinimumHeight(200)
        self._log_edit.setStyleSheet(f"QTextEdit {{ background: #181818; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 5px; padding: 6px; }}")
        log_lay.addWidget(self._log_edit, 1)
        left.addWidget(log_card)

        grid.addLayout(left, 0, 0)
        main.addLayout(grid, 1)
