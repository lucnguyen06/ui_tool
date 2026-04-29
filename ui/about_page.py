from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QHBoxLayout, QPushButton, QTextEdit, QGridLayout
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


class AboutPage(QWidget):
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
        logo_lbl.setPixmap(QPixmap(os.path.join(os.path.dirname(__file__), "..", "lib", "Image", "info.png")).scaled(48, 48, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_lbl.setStyleSheet("background: transparent; border: none;")

        txt_lay = QVBoxLayout()
        txt_lay.setSpacing(4)
        title_lbl = QLabel("About")
        title_lbl.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        desc_lbl = QLabel("Thông tin về RIO Flash Tool")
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

        info_card = _card()
        il = QVBoxLayout(info_card)
        il.setContentsMargins(14, 12, 14, 12)
        il.setSpacing(10)
        il.addWidget(_section_title("THÔNG TIN"))
        app_row = QHBoxLayout()
        icon = QLabel("📱")
        icon.setFont(QFont("Segoe UI Emoji", 36))
        icon.setStyleSheet("background: transparent; border: none;")
        app_row.addWidget(icon)
        app_info = QVBoxLayout()
        name = QLabel("Xiaomi Flash Tool")
        name.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        name.setStyleSheet(f"color: {ACCENT};")
        version = QLabel("Version 1.0.0")
        version.setFont(QFont("Segoe UI", 10))
        version.setStyleSheet(f"color: {TEXT2};")
        date = QLabel("Build: 2026")
        date.setFont(QFont("Segoe UI", 9))
        date.setStyleSheet(f"color: {TEXT3};")
        app_info.addWidget(name)
        app_info.addWidget(version)
        app_info.addWidget(date)
        app_row.addLayout(app_info)
        il.addLayout(app_row)
        left.addWidget(info_card)

        desc_card = _card()
        dl = QVBoxLayout(desc_card)
        dl.setContentsMargins(14, 12, 14, 12)
        dl.setSpacing(6)
        dl.addWidget(_section_title("MÔ TẢ"))
        desc = QLabel(
            "Xiaomi Flash Tool là công cụ chuyên dụng giúp flash ROM, "
            "recovery, boot cho các thiết bị Xiaomi/Redmi/POCO.\n\n"
            "Hỗ trợ chế độ Fastboot, EDL, ADB Sideload.\n"
            "Tự động nhận diện thiết bị và cài driver."
        )
        desc.setFont(QFont("Segoe UI", 10))
        desc.setStyleSheet(f"color: {TEXT2};")
        desc.setWordWrap(True)
        dl.addWidget(desc)
        left.addWidget(desc_card)
        left.addStretch()

        right = QVBoxLayout()
        right.setSpacing(12)

        feat_card = _card()
        fl = QVBoxLayout(feat_card)
        fl.setContentsMargins(14, 12, 14, 12)
        fl.setSpacing(6)
        fl.addWidget(_section_title("TÍNH NĂNG"))
        for feat, icon in [
            ("Flash ROM (Fastboot)", "⚡"), ("Flash ROM (EDL)", "🔒"),
            ("Flash IMG (Boot/Recovery)", "💾"), ("Unlock ABL", "🔓"),
            ("Bypass FRP", "🔑"), ("Driver Manager", "🔧"),
        ]:
            row = QHBoxLayout()
            i = QLabel(icon)
            i.setFont(QFont("Segoe UI Emoji", 13))
            i.setStyleSheet("background: transparent; border: none;")
            t = QLabel(feat)
            t.setFont(QFont("Segoe UI", 11))
            t.setStyleSheet(f"color: {TEXT};")
            row.addWidget(i)
            row.addWidget(t)
            row.addStretch()
            fl.addLayout(row)
        right.addWidget(feat_card)

        cred_card = _card()
        cl = QVBoxLayout(cred_card)
        cl.setContentsMargins(14, 12, 14, 12)
        cl.setSpacing(6)
        cl.addWidget(_section_title("CREDITS"))
        for label_text, value_text in [("Platform", "PyQt6"), ("License", "MIT"), ("Author", "Xiaomi Tool Team")]:
            row = QHBoxLayout()
            l = QLabel(label_text)
            l.setFont(QFont("Segoe UI", 10))
            l.setStyleSheet(f"color: {TEXT2};")
            v = QLabel(value_text)
            v.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
            v.setStyleSheet(f"color: {TEXT};")
            v.setAlignment(Qt.AlignmentFlag.AlignRight)
            row.addWidget(l)
            row.addWidget(v)
            cl.addLayout(row)
        right.addWidget(cred_card)

        link_card = _card()
        ll2 = QVBoxLayout(link_card)
        ll2.setContentsMargins(14, 12, 14, 12)
        ll2.setSpacing(8)
        ll2.addWidget(_section_title("LINKS"))
        for label_text in ["GitHub", "Documentation", "Report Issue"]:
            row = QHBoxLayout()
            l = QLabel(label_text)
            l.setFont(QFont("Segoe UI", 11))
            l.setStyleSheet(f"color: {BLUE};")
            l.setCursor(Qt.CursorShape.PointingHandCursor)
            row.addWidget(l)
            row.addStretch()
            ll2.addLayout(row)
        right.addWidget(link_card)

        grid.addLayout(left, 0, 0)
        grid.addLayout(right, 0, 1)
        main.addLayout(grid)
