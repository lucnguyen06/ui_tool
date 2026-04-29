from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QTextEdit, QGridLayout, QComboBox
)
from PyQt6.QtGui import QFont, QColor, QTextCharFormat, QPixmap
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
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


def _btn_primary(text, color=ACCENT):
    b = QPushButton(text)
    b.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setFixedHeight(34)
    b.setStyleSheet(f"""
        QPushButton {{ background: {color}; color: white; border: none; border-radius: 6px; font-weight: bold; }}
        QPushButton:hover {{ opacity: 0.85; }}
        QPushButton:disabled {{ background: {CARD2}; color: {TEXT3}; }}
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
        QPushButton:disabled {{ background: {CARD2}; color: {TEXT3}; }}
    """)
    return b


def _btn_danger(text):
    b = QPushButton(text)
    b.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setFixedHeight(34)
    b.setStyleSheet(f"""
        QPushButton {{ background: {RED}; color: white; border: none; border-radius: 6px; font-weight: bold; }}
        QPushButton:hover {{ opacity: 0.85; }}
    """)
    return b


class GetpropPage(QWidget):
    deviceStatusChanged = pyqtSignal(bool, str)
    deviceModeChanged = pyqtSignal(bool, str)

    def __init__(self, footer_callback=None):
        super().__init__()
        self._footer_cb = footer_callback
        self._proc = None
        self._running = False
        self._line_buf = ""
        self._serial = None
        self._market_val = "—"
        self._android_val = "—"
        self._incremental_val = "—"
        self._prop_count = 0
        self._elapsed_secs = 0
        self._device_check_timer = QTimer()
        self._device_check_timer.timeout.connect(self._check_device)
        self._device_check_timer.start(3000)
        self._footer_timer = QTimer()
        self._footer_timer.timeout.connect(self._refresh_footer)
        self._adb_mode_reported = False
        self._auto_checked = False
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
        title_lbl = QLabel("Getprop Monitor")
        title_lbl.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        desc_lbl = QLabel("Theo dõi và hiển thị thông số thiết bị Android")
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

        # Left panel
        left = QVBoxLayout()
        left.setSpacing(12)

        dev_card = _card()
        dev_lay = QVBoxLayout(dev_card)
        dev_lay.setContentsMargins(14, 12, 14, 12)
        dev_lay.setSpacing(8)
        dev_lay.addWidget(_section_title("DEVICE STATUS"))

        self._dev_status_dot = QLabel("●")
        self._dev_status_dot.setFont(QFont("Segoe UI", 12))
        self._dev_status_dot.setStyleSheet(f"color: {RED};")
        self._dev_status_lbl = QLabel("Disconnected")
        self._dev_status_lbl.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        self._dev_status_lbl.setStyleSheet(f"color: {RED};")

        dot_row = QHBoxLayout()
        dot_row.addWidget(self._dev_status_dot)
        dot_row.addWidget(self._dev_status_lbl)
        dot_row.addStretch()
        dev_lay.addLayout(dot_row)

        self._serial_lbl = QLabel("Device: —")
        self._serial_lbl.setFont(QFont("Segoe UI", 10))
        self._serial_lbl.setStyleSheet(f"color: {TEXT2};")
        dev_lay.addWidget(self._serial_lbl)

        self._market_lbl = QLabel("Market Name: —")
        self._market_lbl.setFont(QFont("Segoe UI", 10))
        self._market_lbl.setStyleSheet(f"color: {TEXT2};")
        dev_lay.addWidget(self._market_lbl)

        self._android_lbl = QLabel("Android: —")
        self._android_lbl.setFont(QFont("Segoe UI", 10))
        self._android_lbl.setStyleSheet(f"color: {TEXT2};")
        dev_lay.addWidget(self._android_lbl)

        self._incremental_lbl = QLabel("Build: —")
        self._incremental_lbl.setFont(QFont("Segoe UI", 10))
        self._incremental_lbl.setStyleSheet(f"color: {TEXT2};")
        dev_lay.addWidget(self._incremental_lbl)

        left.addWidget(dev_card)

        filter_card = _card()
        fl = QVBoxLayout(filter_card)
        fl.setContentsMargins(14, 12, 14, 12)
        fl.setSpacing(8)
        fl.addWidget(_section_title("FILTER"))

        self._filter_combo = QComboBox()
        self._filter_combo.setFont(QFont("Segoe UI", 11))
        self._filter_combo.setEditable(False)
        self._filter_combo.addItems([
            "All Properties",
            "ro.product.*",
            "ro.build.*",
            "ro.system.*",
            "persist.*",
            "sys.*",
            "debug.*",
            "net.*",
            "gsm.*",
            "bluetooth.*",
        ])
        self._filter_combo.setStyleSheet(f"""
            QComboBox {{
                background: {CARD2};
                color: {TEXT};
                border: 1px solid {BORDER};
                border-radius: 5px;
                padding: 4px 8px;
            }}
            QComboBox:hover {{ border-color: {ACCENT}; }}
            QComboBox::drop-down {{ border: none; }}
            QComboBox QAbstractItemView {{
                background: {CARD2};
                color: {TEXT};
                border: 1px solid {BORDER};
                selection-background-color: {ACCENT};
            }}
        """)
        fl.addWidget(self._filter_combo)

        filter_row = QHBoxLayout()
        filter_row.addWidget(QLabel("Custom:"))
        self._custom_filter = QPushButton("None")
        self._custom_filter.setFont(QFont("Segoe UI", 10))
        self._custom_filter.setCursor(Qt.CursorShape.PointingHandCursor)
        self._custom_filter.setFixedHeight(26)
        self._custom_filter.setStyleSheet(f"""
            QPushButton {{ background: {CARD2}; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 4px; padding: 2px 8px; }}
            QPushButton:hover {{ border-color: {ACCENT}; color: {TEXT}; }}
        """)
        filter_row.addWidget(self._custom_filter)
        filter_row.addStretch()
        fl.addLayout(filter_row)

        left.addWidget(filter_card)

        action_card = _card()
        al = QVBoxLayout(action_card)
        al.setContentsMargins(14, 12, 14, 12)
        al.setSpacing(10)
        al.addWidget(_section_title("ACTIONS"))

        btn_row = QHBoxLayout()
        self._start_btn = _btn_primary("Start", GREEN)
        self._start_btn.clicked.connect(self._on_start)
        self._stop_btn = _btn_danger("Stop")
        self._stop_btn.setVisible(False)
        self._stop_btn.clicked.connect(self._on_stop)
        btn_row.addWidget(self._start_btn)
        btn_row.addWidget(self._stop_btn)
        al.addLayout(btn_row)

        ctrl_row = QHBoxLayout()
        self._refresh_btn = _btn_secondary("Refresh")
        self._refresh_btn.setFixedHeight(30)
        self._refresh_btn.clicked.connect(self._on_refresh)
        self._clear_btn = _btn_secondary("Clear")
        self._clear_btn.setFixedHeight(30)
        self._clear_btn.clicked.connect(self._on_clear)
        ctrl_row.addWidget(self._refresh_btn)
        ctrl_row.addWidget(self._clear_btn)
        al.addLayout(ctrl_row)

        left.addWidget(action_card)

        stats_card = _card()
        sl = QVBoxLayout(stats_card)
        sl.setContentsMargins(14, 12, 14, 12)
        sl.setSpacing(6)
        sl.addWidget(_section_title("STATS"))
        self._prop_count_lbl = QLabel("Properties: 0")
        self._prop_count_lbl.setFont(QFont("Segoe UI", 10))
        self._prop_count_lbl.setStyleSheet(f"color: {TEXT2};")
        sl.addWidget(self._prop_count_lbl)
        self._elapsed_lbl = QLabel("Elapsed: 00:00:00")
        self._elapsed_lbl.setFont(QFont("Segoe UI", 10))
        self._elapsed_lbl.setStyleSheet(f"color: {TEXT2};")
        sl.addWidget(self._elapsed_lbl)
        left.addWidget(stats_card)
        left.addStretch()

        # Right panel - Log output
        right = QVBoxLayout()
        right.setSpacing(12)

        log_card = _card()
        log_lay = QVBoxLayout(log_card)
        log_lay.setContentsMargins(14, 12, 14, 12)
        log_lay.setSpacing(8)

        log_hdr = QHBoxLayout()
        log_hdr.addWidget(_section_title("GETPROP OUTPUT"))
        log_hdr.addStretch()
        self._live_dot = QLabel("●")
        self._live_dot.setFont(QFont("Segoe UI", 10))
        self._live_dot.setStyleSheet(f"color: {TEXT3};")
        log_hdr.addWidget(self._live_dot)
        self._live_lbl = QLabel("Idle")
        self._live_lbl.setFont(QFont("Segoe UI", 9))
        self._live_lbl.setStyleSheet(f"color: {TEXT3};")
        log_hdr.addWidget(self._live_lbl)
        log_lay.addLayout(log_hdr)

        self._log_edit = QTextEdit()
        self._log_edit.setFont(QFont("Consolas", 9))
        self._log_edit.setReadOnly(True)
        self._log_edit.setStyleSheet(f"""
            QTextEdit {{
                background: #181818;
                color: #d0d0d0;
                border: 1px solid {BORDER};
                border-radius: 5px;
                padding: 6px;
            }}
        """)
        log_lay.addWidget(self._log_edit)
        right.addWidget(log_card)

        grid.addLayout(left, 0, 0)
        grid.addLayout(right, 0, 1)
        main.addLayout(grid)

    def on_shown(self):
        if not self._auto_checked:
            self._auto_checked = True
            QTimer.singleShot(500, self._auto_start_if_ready)

    def _auto_start_if_ready(self):
        if self._running:
            return
        adb = self._find_adb()
        if not adb:
            return
        import subprocess, sys
        try:
            result = subprocess.run(
                [adb, "devices"],
                capture_output=True, text=True,
                timeout=5,
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
            )
            lines = result.stdout.strip().split("\n")
            serial = None
            for line in lines[1:]:
                if line.strip() and "\tdevice" in line:
                    serial = line.split()[0]
                    break
            if serial:
                self._serial = serial
                self._set_dev_state(True)
                self._serial_lbl.setText(f"Device: {serial}")
                if not self._running:
                    self._start_getprop(adb, serial)
                elif self._footer_cb:
                    self._footer_cb(serial, "—", "—", "—")
        except Exception:
            pass

    def _check_device(self):
        import subprocess, os, sys
        adb = self._find_adb()
        if not adb:
            self._set_dev_state(False)
            return
        try:
            result = subprocess.run(
                [adb, "devices"],
                capture_output=True, text=True,
                timeout=5,
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
            )
            lines = result.stdout.strip().split("\n")
            found = False
            for line in lines[1:]:
                if line.strip() and "\tdevice" in line:
                    parts = line.split()
                    if parts:
                        serial = parts[0]
                        self._serial = serial
                        found = True
                        self._set_dev_state(True)
                        self._serial_lbl.setText(f"Device: {serial}")
                        if not self._running:
                            self._start_getprop(adb, serial)
                        else:
                            if self._footer_cb:
                                self._footer_cb(serial, "—", "—", "—")
                        break
            if not found:
                self._set_dev_state(False)
        except Exception:
            self._set_dev_state(False)

    def _set_dev_state(self, connected):
        self._adb_mode_reported = False
        serial = self._serial or "—"
        self.deviceStatusChanged.emit(connected, serial)
        if connected:
            self._dev_status_dot.setStyleSheet(f"color: {GREEN};")
            self._dev_status_lbl.setText("Connected")
            self._dev_status_lbl.setStyleSheet(f"color: {GREEN};")
        else:
            self._dev_status_dot.setStyleSheet(f"color: {RED};")
            self._dev_status_lbl.setText("Disconnected")
            self._dev_status_lbl.setStyleSheet(f"color: {RED};")
            self._serial_lbl.setText("Device: —")
            self._market_lbl.setText("Market Name: —")
            self._android_lbl.setText("Android: —")
            self._incremental_lbl.setText("Build: —")
            if self._footer_cb:
                self._footer_cb("—", "—", "—", "—")

    def _find_adb(self):
        import os, sys
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        candidates = [
            os.path.join(base, "lib", "platform-tools", "adb.exe"),
            os.path.join(base, "platform-tools", "adb.exe"),
            os.path.join(base, "bin", "adb.exe"),
            "adb",
        ]
        for c in candidates:
            if os.path.exists(c):
                return c
        if os.system("where adb >nul 2>&1") == 0:
            return "adb"
        return None

    def _on_start(self):
        adb = self._find_adb()
        if not adb:
            self._append_log("ADB not found! Check platform-tools path.", RED)
            return

        import subprocess, sys
        try:
            result = subprocess.run(
                [adb, "devices"],
                capture_output=True, text=True,
                timeout=5,
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
            )
            lines = result.stdout.strip().split("\n")
            serial = None
            for line in lines[1:]:
                if line.strip() and "\tdevice" in line:
                    serial = line.split()[0]
                    break
            if not serial:
                self._append_log("No device connected.", RED)
                return
            self._serial = serial
            self._start_getprop(adb, serial)
        except Exception as e:
            self._append_log(f"Failed to check device: {e}", RED)

    def _refresh_footer(self):
        if self._footer_cb and self._running:
            self._footer_cb(
                self._serial or "—",
                self._market_val,
                self._android_val,
                self._incremental_val,
            )

    def _start_getprop(self, adb, serial):
        import subprocess, sys
        self._append_log(f"Device: {serial}", GREEN)
        self._append_log("Starting getprop monitor...", TEXT2)

        self._proc = subprocess.Popen(
            [adb, "-s", serial, "shell", "getprop"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
        )

        self._running = True
        self._start_btn.setVisible(False)
        self._stop_btn.setVisible(True)
        self._live_dot.setStyleSheet(f"color: {GREEN};")
        self._live_lbl.setText("Live")
        self._live_lbl.setStyleSheet(f"color: {GREEN};")

        self._prop_count = 0
        self._elapsed_secs = 0
        self._elapsed_timer = QTimer()
        self._elapsed_timer.timeout.connect(self._tick_elapsed)
        self._elapsed_timer.start(1000)

        self._footer_timer.start(2000)

        self._read_timer = QTimer()
        self._read_timer.timeout.connect(self._read_output)
        self._read_timer.start(200)

    def _tick_elapsed(self):
        self._elapsed_secs += 1
        h = self._elapsed_secs // 3600
        m = (self._elapsed_secs % 3600) // 60
        s = self._elapsed_secs % 60
        self._elapsed_lbl.setText(f"Elapsed: {h:02d}:{m:02d}:{s:02d}")

    def _read_output(self):
        if not self._proc or self._proc.poll() is not None:
            if self._running:
                self._append_log("Process ended.", WARN)
                self._on_stop()
            return
        try:
            c = self._proc.stdout.read(1)
            while c and c != '':
                if c == '\n':
                    self._line_buf += c
                    line = self._line_buf
                    self._line_buf = ''
                    self._process_prop_line(line)
                else:
                    self._line_buf += c
                c = self._proc.stdout.read(1)
        except ValueError:
            pass
        except Exception:
            pass

    def _process_prop_line(self, line):
        import re
        m = re.match(r'\[(.*?)\]: \[(.*?)\]', line)
        if not m:
            return
        key, val = m.group(1), m.group(2)
        if not val.strip():
            return

        # Extract footer info from live getprop stream
        if self._footer_cb:
            updated = False
            if key == "ro.product.odm.marketname" or key == "ro.product.marketname":
                self._market_lbl.setText(f"Market Name: {val}")
                self._market_val = val
                updated = True
                if not self._adb_mode_reported:
                    self._adb_mode_reported = True
                    self.deviceModeChanged.emit(True, self._serial or "—")
            elif key == "ro.build.version.release":
                self._android_lbl.setText(f"Android: {val}")
                self._android_val = val
                updated = True
            elif key == "ro.build.version.incremental":
                self._incremental_lbl.setText(f"Build: {val}")
                self._incremental_val = val
                updated = True
            if updated:
                self._footer_cb(
                    self._serial or "—",
                    getattr(self, "_market_val", "—"),
                    getattr(self, "_android_val", "—"),
                    getattr(self, "_incremental_val", "—"),
                )

        filter_text = self._filter_combo.currentText()
        if filter_text != "All Properties":
            if not key.startswith(filter_text.rstrip(".*")):
                return

        self._prop_count += 1
        self._prop_count_lbl.setText(f"Properties: {self._prop_count}")

        self._append_prop(key, val)

    def _append_prop(self, key, val):
        import datetime
        t = datetime.datetime.now().strftime("%H:%M:%S")

        key_color = BLUE
        if key.startswith("ro.product"):
            key_color = "#ff7c1f"
        elif key.startswith("ro.build"):
            key_color = GREEN
        elif key.startswith("persist"):
            key_color = WARN
        elif key.startswith("sys") or key.startswith("debug"):
            key_color = "#9b59b6"

        cursor = self._log_edit.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)

        ts_fmt = QTextCharFormat()
        ts_fmt.setForeground(QColor(TEXT3))
        cursor.insertText(f"[{t}] ", ts_fmt)

        key_fmt = QTextCharFormat()
        key_fmt.setForeground(QColor(key_color))
        cursor.insertText(f"{key}", key_fmt)

        sep_fmt = QTextCharFormat()
        sep_fmt.setForeground(QColor(TEXT2))
        cursor.insertText(f"  →  ", sep_fmt)

        val_fmt = QTextCharFormat()
        val_fmt.setForeground(QColor(TEXT))
        cursor.insertText(f"{val}\n", val_fmt)

        self._log_edit.setTextCursor(cursor)
        self._log_edit.ensureCursorVisible()

    def _on_stop(self):
        if self._proc:
            try:
                self._proc.terminate()
                self._proc.wait(timeout=3)
            except Exception:
                try:
                    self._proc.kill()
                except Exception:
                    pass
            self._proc = None

        self._running = False
        self._adb_mode_reported = False
        self._start_btn.setVisible(True)
        self._stop_btn.setVisible(False)
        self._live_dot.setStyleSheet(f"color: {TEXT3};")
        self._live_lbl.setText("Stopped")
        self._live_lbl.setStyleSheet(f"color: {TEXT3};")

        if hasattr(self, '_elapsed_timer'):
            self._elapsed_timer.stop()

        if hasattr(self, '_footer_timer'):
            self._footer_timer.stop()

        self._append_log("Monitor stopped.", WARN)

    def _on_refresh(self):
        if self._running:
            self._on_stop()
        self._on_start()

    def _on_clear(self):
        self._log_edit.clear()
        self._prop_count = 0
        self._prop_count_lbl.setText("Properties: 0")
        self._elapsed_secs = 0
        self._elapsed_lbl.setText("Elapsed: 00:00:00")

    def _append_log(self, msg, color=None):
        import datetime
        t = datetime.datetime.now().strftime("%H:%M:%S")
        color = color or TEXT2
        cursor = self._log_edit.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        fmt = QTextCharFormat()
        fmt.setForeground(QColor(color))
        cursor.insertText(f"[{t}] ", fmt)
        cursor.insertText(msg + "\n", fmt)
        self._log_edit.setTextCursor(cursor)
        self._log_edit.ensureCursorVisible()

    def stop(self):
        self._on_stop()
        if hasattr(self, '_device_check_timer'):
            self._device_check_timer.stop()
