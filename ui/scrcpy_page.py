from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
import os
import subprocess

ACCENT = "#ff7c1f"
SURFACE = "#1a1a1a"
CARD = "#232323"
BORDER = "#2e2e2e"
TEXT = "#d0d0d0"
TEXT2 = "#888888"


class ScrcpyPage(QWidget):
    def __init__(self):
        super().__init__()
        self._build_ui()

    def _build_ui(self):
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(12)

        title = QLabel("Share Screen")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        lay.addWidget(title)

        desc = QLabel("Chia sẻ màn hình thiết bị qua desktop qua USB Debugging.")
        desc.setFont(QFont("Segoe UI", 10))
        desc.setStyleSheet("color: #888888; background: transparent; border: none;")
        lay.addWidget(desc)

        lay.addSpacing(10)

        card = QWidget()
        card.setStyleSheet(f"background: {CARD}; border: 1px solid {BORDER}; border-radius: 8px;")
        card_lay = QVBoxLayout(card)
        card_lay.setContentsMargins(20, 20, 20, 20)
        card_lay.setSpacing(12)

        info = QLabel("📱  Thiết bị cần bật USB Debugging để sử dụng tính năng này.")
        info.setFont(QFont("Segoe UI", 10))
        info.setStyleSheet("color: #aaaaaa; background: transparent; border: none;")
        card_lay.addWidget(info)

        self._status_lbl = QLabel("⚠️  Chưa khởi động")
        self._status_lbl.setFont(QFont("Segoe UI", 10))
        self._status_lbl.setStyleSheet("color: #888888; background: transparent; border: none;")
        card_lay.addWidget(self._status_lbl)

        btn_lay = QHBoxLayout()
        btn_lay.setSpacing(10)

        self._start_btn = QPushButton("▶  Start")
        self._start_btn.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        self._start_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._start_btn.setFixedHeight(36)
        self._start_btn.setStyleSheet(f"""
            QPushButton {{ background: {ACCENT}; color: white; border: none; border-radius: 6px; }}
            QPushButton:hover {{ background: #ff9033; }}
        """)
        self._start_btn.clicked.connect(self._start_scrcpy)
        btn_lay.addWidget(self._start_btn)

        card_lay.addLayout(btn_lay)
        lay.addWidget(card)
        lay.addStretch()

    def _start_scrcpy(self):
        scrcpy_exe = os.path.abspath(r"lib\scrcpy-win64-v3.3.4\scrcpy.exe")
        if not os.path.exists(scrcpy_exe):
            self._status_lbl.setText("❌  Không tìm thấy scrcpy.exe")
            self._status_lbl.setStyleSheet("color: #ff4444; background: transparent; border: none;")
            return
        self._status_lbl.setText("🔄  Đang khởi động scrcpy...")
        self._status_lbl.setStyleSheet("color: #ffaa00; background: transparent; border: none;")
        subprocess.Popen([scrcpy_exe], cwd=os.path.dirname(scrcpy_exe))
