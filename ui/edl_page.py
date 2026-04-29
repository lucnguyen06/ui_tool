from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QFileDialog, QProgressBar, QTextEdit, QGridLayout, QCheckBox, QRadioButton, QLineEdit
)
from PyQt6.QtGui import QFont, QColor, QTextCharFormat, QPixmap, QPainter, QPen
from PyQt6.QtCore import Qt, QTimer, QRect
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
    b.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setFixedHeight(36)
    b.setStyleSheet(f"""
        QPushButton {{ background: {color}; color: white; border: none; border-radius: 6px; font-weight: bold; }}
        QPushButton:hover {{ opacity: 0.88; }}
        QPushButton:disabled {{ background: {CARD2}; color: {TEXT3}; }}
    """)
    return b


def _btn_danger(text):
    b = QPushButton(text)
    b.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setFixedHeight(36)
    b.setStyleSheet(f"""
        QPushButton {{ background: {RED}; color: white; border: none; border-radius: 6px; font-weight: bold; }}
        QPushButton:hover {{ opacity: 0.88; }}
    """)
    return b


def _btn_secondary(text):
    b = QPushButton(text)
    b.setFont(QFont("Segoe UI", 10))
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    b.setFixedHeight(28)
    b.setStyleSheet(f"""
        QPushButton {{ background: {CARD2}; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 5px; }}
        QPushButton:hover {{ background: #2e2e2e; color: {TEXT}; }}
    """)
    return b


def _info_row(label, value, value_color=TEXT):
    row = QHBoxLayout()
    row.setSpacing(8)
    l = QLabel(label)
    l.setFont(QFont("Segoe UI", 10))
    l.setStyleSheet(f"color: {TEXT2};")
    v = QLabel(value)
    v.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
    v.setStyleSheet(f"color: {value_color};")
    v.setAlignment(Qt.AlignmentFlag.AlignRight)
    row.addWidget(l)
    row.addWidget(v)
    return row


class UnicodeCheckBox(QCheckBox):
    def __init__(self, text, tick_color=GREEN):
        super().__init__(text)
        self._tick_color = tick_color
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(24)
        self.setStyleSheet("QCheckBox { background: transparent; border: none; padding-left: 0px; }")

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        box_size = 16
        box_y = (self.height() - box_size) // 2
        box_rect = QRect(0, box_y, box_size, box_size)

        if self.isChecked():
            painter.setBrush(QColor(self._tick_color))
            painter.setPen(QPen(QColor(self._tick_color), 1))
            painter.drawRoundedRect(box_rect, 3, 3)

            painter.setPen(QPen(QColor("#1a1a24")))
            font = painter.font()
            font.setPointSize(11)
            font.setBold(True)
            painter.setFont(font)
            painter.drawText(box_rect, Qt.AlignmentFlag.AlignCenter, "✓")
        else:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor(TEXT3), 1))
            painter.drawRoundedRect(box_rect, 3, 3)

        painter.setPen(QPen(QColor(TEXT)))
        font = painter.font()
        font.setPointSize(9)
        font.setBold(False)
        painter.setFont(font)
        text_rect = QRect(22, 0, self.width() - 22, self.height())
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, self.text())


class EdlPage(QWidget):
    def __init__(self):
        super().__init__()
        self._file_path = ""
        self._elf_path = ""
        self._build_ui()

    def _build_ui(self):
        main = QVBoxLayout(self)
        main.setContentsMargins(16, 16, 16, 16)
        main.setSpacing(12)

        # ─── PAGE HEADER ───
        hdr_card = _card()
        hdr_lay = QHBoxLayout(hdr_card)
        hdr_lay.setContentsMargins(16, 14, 16, 14)
        hdr_lay.setSpacing(14)
        hdr_lay.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        logo_lbl = QLabel()
        logo_lbl.setFixedSize(48, 48)
        logo_lbl.setPixmap(QPixmap(os.path.join(os.path.dirname(__file__), "..", "lib", "Image", "shield.png")).scaled(48, 48, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_lbl.setStyleSheet("background: transparent; border: none;")

        txt_lay = QVBoxLayout()
        txt_lay.setSpacing(4)
        title_lbl = QLabel("Flash ROM qua EDL (Qualcomm)")
        title_lbl.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        desc_lbl = QLabel("Flash ROM (.tgz, .zip) cho thiết bị Xiaomi qua chế độ EDL (9008)")
        desc_lbl.setFont(QFont("Segoe UI", 10))
        desc_lbl.setStyleSheet(f"color: {TEXT2}; background: transparent; border: none;")
        txt_lay.addWidget(title_lbl)
        txt_lay.addWidget(desc_lbl)

        hdr_lay.addWidget(logo_lbl)
        hdr_lay.addLayout(txt_lay)
        hdr_lay.addStretch()
        main.addWidget(hdr_card)

        # ─── DEVICE INFO ROW ───
        dev_row = QHBoxLayout()
        dev_row.setSpacing(12)

        # Left: Connection Status
        left_card = _card()
        left_lay = QVBoxLayout(left_card)
        left_lay.setContentsMargins(14, 12, 14, 12)
        left_lay.setSpacing(6)
        left_lay.addWidget(_section_title("THIẾT BỊ"))

        left_lay.addLayout(_info_row("Trạng thái:", "Chưa kết nối"))
        left_lay.addLayout(_info_row("Chế độ:", "—"))
        left_lay.addLayout(_info_row("Port:", "—"))
        left_lay.addLayout(_info_row("Chipset:", "—"))
        left_lay.addLayout(_info_row("Serial:", "—"))
        dev_row.addWidget(left_card, 1)

        # Right: Device Details
        right_card = _card()
        right_lay = QVBoxLayout(right_card)
        right_lay.setContentsMargins(14, 12, 14, 12)
        right_lay.setSpacing(6)

        top_row = QHBoxLayout()
        top_row.addWidget(_section_title("THÔNG TIN THIẾT BỊ"))
        top_row.addStretch()
        refresh_btn = _btn_secondary("Làm mới")
        refresh_btn.setFixedSize(70, 24)
        top_row.addWidget(refresh_btn)
        right_lay.addLayout(top_row)

        right_lay.addLayout(_info_row("Model:", "—"))
        right_lay.addLayout(_info_row("OEM:", "—"))
        right_lay.addLayout(_info_row("SoC:", "—"))
        right_lay.addLayout(_info_row("Firehose:", "—"))
        right_lay.addLayout(_info_row("Auth:", "—"))
        dev_row.addWidget(right_card, 1)

        main.addLayout(dev_row)

        # ─── FILE SELECTION ───
        file_card = _card()
        file_lay = QHBoxLayout(file_card)
        file_lay.setContentsMargins(14, 12, 14, 12)
        file_lay.setSpacing(12)

        file_lay.addWidget(_section_title("CHỌN FILE ROM"))

        self._file_input = QLineEdit()
        self._file_input.setFont(QFont("Segoe UI", 10))
        self._file_input.setPlaceholderText("D:\\ROMs\\miui_VENUSGlobal...")
        self._file_input.setStyleSheet(f"""
            QLineEdit {{ background: {CARD2}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 4px; padding: 6px 10px; }}
            QLineEdit::placeholder {{ color: {TEXT3}; }}
        """)
        self._file_input.setFixedHeight(32)
        file_lay.addWidget(self._file_input, 1)

        browse_btn = _btn_secondary("Chọn file")
        browse_btn.setFixedHeight(32)
        browse_btn.clicked.connect(self._select_rom)
        file_lay.addWidget(browse_btn)

        check_btn = _btn_secondary("Kiểm tra")
        check_btn.setFixedHeight(32)
        file_lay.addWidget(check_btn)

        main.addWidget(file_card)

        # ─── OPTIONS | AUTH | PROGRESS ───
        three_col = QHBoxLayout()
        three_col.setSpacing(12)

        # COL 1: Options
        opt_card = _card()
        opt_lay = QVBoxLayout(opt_card)
        opt_lay.setContentsMargins(14, 12, 14, 12)
        opt_lay.setSpacing(6)
        opt_lay.addWidget(_section_title("TÙY CHỌN FLASH"))

        wipe_opts = [
            ("Auto Reboot", True),
            ("Wipe Dalvik / ART Cache", True),
            ("Wipe System", True),
            ("Wipe Metadata", True),
            ("Wipe Data", True),
            ("Wipe MI Account (Anti Relock)", True),
            ("Wipe Cache", True),
            ("Lock Bootloader", False),
            ("Wipe Vendor", True),
        ]
        self._checkboxes = {}
        for opt_text, default in wipe_opts:
            cb = UnicodeCheckBox(opt_text)
            cb.setFont(QFont("Segoe UI", 9))
            cb.setChecked(default)
            self._checkboxes[opt_text] = cb
            opt_lay.addWidget(cb)

        opt_lay.addStretch()
        three_col.addWidget(opt_card, 2)

        # COL 2: Auth Firehose
        auth_card = _card()
        auth_lay = QVBoxLayout(auth_card)
        auth_lay.setContentsMargins(14, 12, 14, 12)
        auth_lay.setSpacing(6)
        auth_lay.addWidget(_section_title("AUTH FIREHOSE"))

        self._auth_auto = QRadioButton("Tự động (Tool tự chọn)")
        self._auth_manual = QRadioButton("Chọn thủ công")
        self._auth_elf = QRadioButton("Chọn file elf")
        for rb in [self._auth_auto, self._auth_manual, self._auth_elf]:
            rb.setFont(QFont("Segoe UI", 9))
            rb.setCursor(Qt.CursorShape.PointingHandCursor)
            rb.setStyleSheet(f"""
                QRadioButton {{ color: {TEXT}; spacing: 6px; }}
                QRadioButton::indicator {{ width: 13px; height: 13px; border-radius: 6px; border: 1px solid #444444; background: {CARD2}; }}
                QRadioButton::indicator:checked {{ background: {BLUE}; border-color: {BLUE}; }}
            """)
            auth_lay.addWidget(rb)
        self._auth_auto.setChecked(True)

        auth_lay.addSpacing(8)

        # ELF file selection
        elf_row = QHBoxLayout()
        elf_row.setSpacing(6)
        self._elf_input = QLineEdit()
        self._elf_input.setFont(QFont("Segoe UI", 9))
        self._elf_input.setPlaceholderText("prog_firehose_*.elf")
        self._elf_input.setStyleSheet(f"""
            QLineEdit {{ background: {CARD2}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 4px; padding: 4px 8px; }}
            QLineEdit::placeholder {{ color: {TEXT3}; }}
        """)
        elf_row.addWidget(self._elf_input, 1)

        browse_elf = _btn_secondary("...")
        browse_elf.setFixedSize(32, 24)
        browse_elf.clicked.connect(self._select_elf)
        elf_row.addWidget(browse_elf)

        auth_lay.addLayout(elf_row)

        auth_lay.addStretch()
        three_col.addWidget(auth_card, 1)

        # COL 3: Progress
        prog_card = _card()
        prog_lay = QVBoxLayout(prog_card)
        prog_lay.setContentsMargins(14, 12, 14, 12)
        prog_lay.setSpacing(10)
        prog_lay.addWidget(_section_title("TIẾN TRÌNH"))

        self._prog_pct = QLabel("0%")
        self._prog_pct.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        self._prog_pct.setStyleSheet(f"color: {TEXT2};")
        self._prog_pct.setAlignment(Qt.AlignmentFlag.AlignCenter)
        prog_lay.addWidget(self._prog_pct)

        self._prog_bar = QProgressBar()
        self._prog_bar.setFixedHeight(12)
        self._prog_bar.setTextVisible(False)
        self._prog_bar.setStyleSheet(f"""
            QProgressBar {{ background: {CARD2}; border: none; border-radius: 6px; }}
            QProgressBar::chunk {{ background: {BLUE}; border-radius: 6px; }}
        """)
        prog_lay.addWidget(self._prog_bar)

        self._flash_btn = _btn_primary("Bắt đầu Flash", BLUE)
        self._flash_btn.clicked.connect(self._on_flash)
        prog_lay.addWidget(self._flash_btn)

        self._stop_btn = _btn_danger("Dừng")
        self._stop_btn.setVisible(False)
        prog_lay.addWidget(self._stop_btn)

        prog_lay.addStretch()
        three_col.addWidget(prog_card, 1)

        main.addLayout(three_col)

        # ─── LOG ───
        log_card = _card()
        log_lay = QVBoxLayout(log_card)
        log_lay.setContentsMargins(14, 12, 14, 12)
        log_lay.setSpacing(8)

        log_hdr = QHBoxLayout()
        log_hdr.addWidget(_section_title("LOG"))
        log_hdr.addStretch()
        clear = _btn_secondary("Xóa log")
        clear.setFixedSize(60, 24)
        clear.clicked.connect(self._clear_log)
        log_hdr.addWidget(clear)
        log_lay.addLayout(log_hdr)

        self._log_edit = QTextEdit()
        self._log_edit.setFont(QFont("Consolas", 9))
        self._log_edit.setReadOnly(True)
        self._log_edit.setMinimumHeight(80)
        self._log_edit.setStyleSheet(f"QTextEdit {{ background: #181818; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 5px; padding: 6px; }}")
        self._log_edit.setPlaceholderText("Chưa có hoạt động...")
        log_lay.addWidget(self._log_edit, 1)

        main.addWidget(log_card)

    def _select_rom(self):
        path, _ = QFileDialog.getOpenFileName(self, "Chọn ROM", "", "ROM Files (*.tgz *.zip *.bin);;All Files (*)")
        if path:
            self._file_path = path
            self._file_input.setText(path)
            self._log(f"Đã chọn: {os.path.basename(path)} ({self._format_size(os.path.getsize(path))})", "success")

    def _select_elf(self):
        path, _ = QFileDialog.getOpenFileName(self, "Chọn ELF", "", "ELF Files (*.elf);;All Files (*)")
        if path:
            self._elf_path = path
            self._elf_input.setText(os.path.basename(path))
            self._log(f"Đã chọn ELF: {os.path.basename(path)}", "info")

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
        self._log_edit.setPlaceholderText("Chưa có hoạt động...")

    def _on_flash(self):
        if not self._file_path:
            self._log("Vui lòng chọn file ROM trước!", "error")
            return
        self._flash_btn.setVisible(False)
        self._stop_btn.setVisible(True)
        self._prog_bar.setValue(0)
        self._prog_pct.setText("0%")
        self._log("═══════════════════════════════════", "system")
        self._log("Bắt đầu flash ROM qua EDL...", "system")
        self._progress_val = 0.0
        self._progress_timer = QTimer()
        self._progress_timer.timeout.connect(self._update_progress)
        self._progress_timer.start(100)

    def _update_progress(self):
        self._progress_val += 2 + (100 - self._progress_val) * 0.04
        if self._progress_val > 100:
            self._progress_val = 100
        pct = int(self._progress_val)
        self._prog_bar.setValue(pct)
        self._prog_pct.setText(f"{pct}%")
        if self._progress_val >= 100:
            self._progress_timer.stop()
            self._flash_btn.setVisible(True)
            self._stop_btn.setVisible(False)
            self._prog_pct.setStyleSheet(f"color: {GREEN};")
            self._log("═══════════════════════════════════", "system")
            self._log("Flash hoàn tất!", "success")

    @staticmethod
    def _format_size(b):
        if b < 1048576: return f"{b/1024:.1f} KB"
        if b < 1073741824: return f"{b/1048576:.1f} MB"
        return f"{b/1073741824:.2f} GB"
