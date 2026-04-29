from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QHBoxLayout, QCheckBox, QPushButton, QTextEdit, QGridLayout
from PyQt6.QtGui import QFont, QColor, QTextCharFormat, QPixmap
from PyQt6.QtCore import Qt
import os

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


class SettingsPage(QWidget):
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
        logo_lbl.setPixmap(QPixmap(os.path.join(os.path.dirname(__file__), "..", "lib", "Image", "settings.png")).scaled(48, 48, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_lbl.setStyleSheet("background: transparent; border: none;")

        txt_lay = QVBoxLayout()
        txt_lay.setSpacing(4)
        title_lbl = QLabel("Settings")
        title_lbl.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        desc_lbl = QLabel("Tùy chỉnh cài đặt ứng dụng")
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

        gen_card = _card()
        gl = QVBoxLayout(gen_card)
        gl.setContentsMargins(14, 12, 14, 12)
        gl.setSpacing(6)
        gl.addWidget(_section_title("GENERAL"))
        for opt_text, checked in [("Auto Reboot after flash", True), ("Confirm before flashing", True), ("Play sound on complete", True), ("Flash ROM Fastboot", True)]:
            cb = QCheckBox(opt_text)
            cb.setFont(QFont("Segoe UI", 11))
            cb.setCursor(Qt.CursorShape.PointingHandCursor)
            cb.setChecked(checked)
            cb.setStyleSheet(f"""
                QCheckBox {{ color: {TEXT}; spacing: 8px; }}
                QCheckBox::indicator {{ width: 16px; height: 16px; border-radius: 3px; border: 1px solid {ACCENT}; background: {CARD2}; }}
                QCheckBox::indicator:checked {{ background: {ACCENT}; border: 1px solid {ACCENT}; image: url("{os.path.join(os.path.dirname(__file__), "..", "lib", "Image", "tick.png")}"); }}
                QCheckBox::indicator:unchecked:hover {{ border: 1px solid {ACCENT}; }}
            """)
            gl.addWidget(cb)
        left.addWidget(gen_card)

        path_card = _card()
        pl = QVBoxLayout(path_card)
        pl.setContentsMargins(14, 12, 14, 12)
        pl.setSpacing(8)
        pl.addWidget(_section_title("PATHS"))
        for label_text in ["ROM Directory", "Output Log Directory", "ADB Path"]:
            row = QHBoxLayout()
            l = QLabel(label_text)
            l.setFont(QFont("Segoe UI", 11))
            l.setStyleSheet(f"color: {TEXT};")
            row.addWidget(l)
            row.addStretch()
            browse = _btn_secondary("Browse")
            browse.setFixedSize(60, 26)
            row.addWidget(browse)
            pl.addLayout(row)
        left.addWidget(path_card)
        left.addStretch()

        right = QVBoxLayout()
        right.setSpacing(12)

        theme_card = _card()
        tl2 = QVBoxLayout(theme_card)
        tl2.setContentsMargins(14, 12, 14, 12)
        tl2.setSpacing(6)
        tl2.addWidget(_section_title("APPEARANCE"))
        for name, color in [("Dark (Default)", "#ff7c1f"), ("Light", "#ffffff"), ("OLED Black", "#000000")]:
            row = QHBoxLayout()
            dot = QLabel("●")
            dot.setFont(QFont("Segoe UI", 8))
            dot.setStyleSheet(f"color: {color};")
            n = QLabel(name)
            n.setFont(QFont("Segoe UI", 11))
            n.setStyleSheet(f"color: {TEXT};")
            row.addWidget(dot)
            row.addWidget(n)
            row.addStretch()
            tl2.addLayout(row)
        right.addWidget(theme_card)

        save_card = _card()
        sal = QVBoxLayout(save_card)
        sal.setContentsMargins(14, 12, 14, 12)
        sal.setSpacing(10)
        sal.addWidget(_section_title("ACTIONS"))
        sal.addWidget(_btn_primary("Save Settings", ACCENT))
        sal.addWidget(_btn_secondary("Reset to Default"))
        right.addWidget(save_card)

        log_card = _card()
        ll = QVBoxLayout(log_card)
        ll.setContentsMargins(14, 12, 14, 12)
        ll.setSpacing(8)
        lh = QHBoxLayout()
        lh.addWidget(_section_title("LOG"))
        lh.addStretch()
        clr = _btn_secondary("Clear")
        clr.setFixedSize(46, 22)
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
