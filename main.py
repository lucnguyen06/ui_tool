import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QStackedWidget, QStatusBar, QPushButton, QMenu
)
from PyQt6.QtGui import QFont, QColor, QPalette, QPixmap
import os
import subprocess
from PyQt6.QtCore import Qt, QPoint, QTimer, QProcess

from ui import (
    Sidebar, FastbootPage, EdlPage, FlashImgPage, AblPage, FrpPage,
    DriverPage, SettingsPage, AboutPage, GetpropPage
)

ACCENT = "#ff7c1f"
SURFACE = "#1a1a1a"
CARD = "#232323"
BORDER = "#2e2e2e"
TEXT = "#d0d0d0"
TEXT2 = "#888888"


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("RIO Flash Tool")
        self.setStyleSheet(f"background: {SURFACE};")
        self._build_ui()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_lay = QVBoxLayout(central)
        main_lay.setContentsMargins(0, 0, 0, 0)
        main_lay.setSpacing(0)

        # ─── HEADER BAR ───
        header = QWidget()
        header.setFixedHeight(48)
        header.setStyleSheet(f"background: {SURFACE}; border-bottom: 1px solid {BORDER};")
        header.setCursor(Qt.CursorShape.SizeAllCursor)

        hl = QHBoxLayout(header)
        hl.setContentsMargins(16, 0, 0, 0)
        hl.setSpacing(0)

        logo = QLabel()
        logo.setFixedSize(28, 28)
        logo.setStyleSheet("background: transparent; border: none;")
        pixmap = QPixmap(r"lib\Image\logo.png")
        if not pixmap.isNull():
            logo.setPixmap(pixmap.scaled(28, 28, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        else:
            logo.setText("📱")
            logo.setFont(QFont("Segoe UI Emoji", 18))
        hl.addWidget(logo)

        title = QLabel("RIO FLASH TOOL")
        title.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        title.setStyleSheet("color: #e0e0e0; background: transparent; border: none; letter-spacing: 1px;")
        hl.addWidget(title)

        hl.addSpacing(20)

        self._dev_status_lbl = QLabel("Không có thiết bị")
        self._dev_status_lbl.setFont(QFont("Segoe UI", 10))
        self._dev_status_lbl.setStyleSheet(f"color: {TEXT2}; background: transparent; border: none;")
        hl.addWidget(self._dev_status_lbl)

        hl.addStretch()

        btn_devmgr = QPushButton("Device Manager")
        btn_devmgr.setFont(QFont("Segoe UI", 10))
        btn_devmgr.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_devmgr.setFixedSize(110, 30)
        btn_devmgr.setStyleSheet(f"""
            QPushButton {{ background: {CARD}; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 4px; }}
            QPushButton:hover {{ background: #2e2e2e; color: {TEXT}; }}
        """)
        btn_devmgr.clicked.connect(self._open_device_manager)
        hl.addWidget(btn_devmgr)
        hl.addSpacing(6)

        for label_text, action in [
            ("Reboot Controls", self._show_reboot_menu),
            ("Share Screen", self._open_scrcpy),
            ("CMD", lambda: subprocess.Popen("start cmd /k cd /d \"" + os.path.abspath(r"lib\platform-tools") + "\"", shell=True)),
        ]:
            btn = QPushButton(label_text)
            btn.setFont(QFont("Segoe UI", 10))
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setFixedSize(120 if label_text == "Reboot Controls" else 80, 30)
            btn.setStyleSheet(f"""
                QPushButton {{ background: {CARD}; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 4px; }}
                QPushButton:hover {{ background: #2e2e2e; color: {TEXT}; }}
            """)
            btn.clicked.connect(action)
            hl.addWidget(btn)
            hl.addSpacing(6)

        header.mousePressEvent = lambda _: None

        main_lay.addWidget(header)

        # ─── BODY ───
        body = QWidget()
        body.setStyleSheet("background: #1e1e1e;")
        body_lay = QHBoxLayout(body)
        body_lay.setContentsMargins(0, 0, 0, 0)
        body_lay.setSpacing(0)

        self.sidebar = Sidebar()
        self.sidebar.selectionChanged.connect(self._on_nav)
        body_lay.addWidget(self.sidebar)

        self.content = QWidget()
        self.content.setStyleSheet("background: #1e1e1e;")
        content_lay = QVBoxLayout(self.content)
        content_lay.setContentsMargins(24, 16, 24, 16)
        content_lay.setSpacing(0)

        self.stacked = QStackedWidget()
        self.fastboot_page = FastbootPage(self._update_footer)
        self.edl_page = EdlPage()
        self.flashimg_page = FlashImgPage()
        self.abl_page = AblPage()
        self.frp_page = FrpPage()
        self.driver_page = DriverPage()
        self.getprop_page = GetpropPage(self._update_footer)
        self.getprop_page.deviceModeChanged.connect(self._on_dev_mode_changed)
        self.settings_page = SettingsPage()
        self.about_page = AboutPage()

        self.stacked.addWidget(self.fastboot_page)
        self.stacked.addWidget(self.edl_page)
        self.stacked.addWidget(self.flashimg_page)
        self.stacked.addWidget(self.abl_page)
        self.stacked.addWidget(self.frp_page)
        self.stacked.addWidget(self.driver_page)
        self.stacked.addWidget(self.getprop_page)
        self.stacked.addWidget(self.settings_page)
        self.stacked.addWidget(self.about_page)

        content_lay.addWidget(self.stacked)
        body_lay.addWidget(self.content, 1)
        main_lay.addWidget(body, 1)

        # ─── FOOTER ───
        self._footer = QStatusBar()
        self._footer.setFont(QFont("Segoe UI", 11))
        self._footer.setStyleSheet(
            f"background: {SURFACE}; color: #666666; border-top: 1px solid {BORDER};"
        )
        self._footer_label = QLabel("RIO Flash Tool v1.0  |  Windows 10/11  |  Phiên bản mới nhất")
        self._footer_label.setFont(QFont("Segoe UI", 11))
        self._footer_label.setStyleSheet("background: transparent; color: #666666; border: none;")
        self._footer.addPermanentWidget(self._footer_label)
        self.setStatusBar(self._footer)

    def _update_footer(self, device="—", market="—", android="—", build="—"):
        self._footer.showMessage(
            f"  {device}  |  {market}  |  Android {android}  |  Build {build}"
        )

    def _open_device_manager(self):
        os.startfile("devmgmt.msc")

    def _open_scrcpy(self):
        scrcpy_exe = os.path.abspath(r"lib\scrcpy-win64-v3.3.4\scrcpy.exe")
        if os.path.exists(scrcpy_exe):
            subprocess.Popen([scrcpy_exe], cwd=os.path.dirname(scrcpy_exe))
        else:
            self._status_lbl.setText("❌  Không tìm thấy scrcpy.exe")
            self._status_lbl.setStyleSheet("color: #ff4444; background: transparent; border: none;")

    def _exec_adb(self, args):
        adb_exe = os.path.abspath(r"lib\platform-tools\adb.exe")
        subprocess.Popen([adb_exe] + args, cwd=os.path.dirname(adb_exe))

    def _exec_fastboot(self, args):
        fastboot_exe = os.path.abspath(r"lib\platform-tools\fastboot.exe")
        subprocess.Popen([fastboot_exe] + args, cwd=os.path.dirname(fastboot_exe))

    def _show_reboot_menu(self):
        menu = QMenu(self)
        menu.setStyleSheet(f"""
            QMenu {{
                background: #2a2a2a;
                color: #d0d0d0;
                border: 1px solid #3a3a3a;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 8px 16px;
            }}
            QMenu::item:selected {{
                background: #ff7c1f;
                color: white;
            }}
        """)
        menu.addAction("adb reboot -p", lambda: self._exec_adb(["reboot", "-p"]))
        menu.addAction("adb reboot", lambda: self._exec_adb(["reboot"]))
        menu.addAction("adb reboot bootloader", lambda: self._exec_adb(["reboot", "bootloader"]))
        menu.addAction("adb reboot recovery", lambda: self._exec_adb(["reboot", "recovery"]))
        menu.addSeparator()
        menu.addAction("fastboot reboot", lambda: self._exec_fastboot(["reboot"]))
        menu.addAction("fastboot reboot recovery", lambda: self._exec_fastboot(["reboot", "recovery"]))
        menu.addAction("fastboot reboot fastboot", lambda: self._exec_fastboot(["reboot", "fastboot"]))
        menu.addAction("fastboot reboot bootloader", lambda: self._exec_fastboot(["reboot", "bootloader"]))
        menu.addSeparator()
        menu.addAction("fastboot oem edl", lambda: self._exec_fastboot(["oem", "edl"]))
        menu.addAction("fastboot reboot edl", lambda: self._exec_fastboot(["reboot", "edl"]))
        btn = self.sender()
        pos = btn.mapToGlobal(QPoint(0, btn.height()))
        menu.exec(pos)

    def _on_dev_mode_changed(self, is_adb, serial):
        if is_adb:
            self._dev_status_lbl.setText("Thiết bị đã kết nối (ADB)")
            self._dev_status_lbl.setStyleSheet(f"color: #00d4aa; background: transparent; border: none;")

    def _on_nav(self, key):
        pages = {
            "flash-fastboot": 0,
            "flash-edl": 1,
            "flash-img": 2,
            "unlock-abl": 3,
            "bypass-frp": 4,
            "driver": 5,
            "getprop": 6,
            "settings": 7,
            "about": 8,
        }
        idx = pages.get(key, 0)
        self.stacked.setCurrentIndex(idx)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor(0x1a, 0x1a, 0x1a))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(0xd0, 0xd0, 0xd0))
    palette.setColor(QPalette.ColorRole.Base, QColor(0x23, 0x23, 0x23))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(0x1e, 0x1e, 0x1e))
    palette.setColor(QPalette.ColorRole.Text, QColor(0xd0, 0xd0, 0xd0))
    palette.setColor(QPalette.ColorRole.Button, QColor(0x23, 0x23, 0x23))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(0xd0, 0xd0, 0xd0))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(0xff, 0x7c, 0x1f))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor(0x1a, 0x1a, 0x1a))
    app.setPalette(palette)

    app.setFont(QFont("Segoe UI", 10))

    win = MainWindow()
    win.show()
    sys.exit(app.exec())
