from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QFileDialog, QProgressBar, QTextEdit, QGridLayout, QCheckBox,
    QComboBox, QLineEdit
)
from PyQt6.QtGui import QFont, QColor, QTextCharFormat, QPixmap, QPainter, QPen
from PyQt6.QtCore import Qt, QTimer, QRect
import os

ORANGE = "#ff7c1f"
GREEN = "#00d4aa"
RED = "#ff4d4d"
BLUE = "#4d8af0"
WARN = "#ffc542"
PURPLE = "#9B59B6"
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


def _btn_primary(text, color=PURPLE):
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
        QPushButton {{ background: {CARD2}; color: {TEXT2}; border: 1px solid {BORDER}; border-radius: 6px; }}
        QPushButton:hover {{ background: #333; color: {TEXT}; }}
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


class FlashImgPage(QWidget):
    def __init__(self):
        super().__init__()
        self._img_file = ""
        self._selected_partition = "boot"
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
        logo_lbl.setPixmap(QPixmap(os.path.join(os.path.dirname(__file__), "..", "lib", "Image", "folder.png")).scaled(48, 48, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_lbl.setStyleSheet("background: transparent; border: none;")

        txt_lay = QVBoxLayout()
        txt_lay.setSpacing(4)
        title_lbl = QLabel("Flash IMG (Boot / Recovery)")
        title_lbl.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        title_lbl.setStyleSheet("color: #e0e0e0; background: transparent; border: none;")
        desc_lbl = QLabel("Flash các phân vùng (.img) qua chế độ Fastboot")
        desc_lbl.setFont(QFont("Segoe UI", 10))
        desc_lbl.setStyleSheet(f"color: {TEXT2}; background: transparent; border: none;")
        txt_lay.addWidget(title_lbl)
        txt_lay.addWidget(desc_lbl)

        hdr_lay.addWidget(logo_lbl)
        hdr_lay.addLayout(txt_lay)
        hdr_lay.addStretch()
        main.addWidget(hdr_card)

        # ─── DEVICE INFO ───
        dev_card = _card()
        dev_lay = QHBoxLayout(dev_card)
        dev_lay.setContentsMargins(14, 12, 14, 12)
        dev_lay.setSpacing(14)

        left_dev = QVBoxLayout()
        left_dev.setSpacing(6)
        left_dev.addWidget(_section_title("THIẾT BỊ"))
        left_dev.addLayout(_info_row("Trạng thái:", "Chưa kết nối"))
        left_dev.addLayout(_info_row("Serial:", "—"))
        left_dev.addLayout(_info_row("Model:", "—"))
        left_dev.addLayout(_info_row("Product:", "—"))
        left_dev.addStretch()

        right_dev = QVBoxLayout()
        right_dev.setSpacing(6)
        refresh_btn = _btn_secondary("Làm mới")
        refresh_btn.setFixedSize(70, 24)
        right_dev.addWidget(refresh_btn)
        right_dev.addStretch()

        dev_lay.addLayout(left_dev, 1)
        dev_lay.addLayout(right_dev, 1)
        main.addWidget(dev_card)

        # ─── MAIN CONTENT (3:7) ───
        main_row = QHBoxLayout()
        main_row.setSpacing(12)

        # LEFT: Chọn Phân Vùng
        left_card = _card()
        left_lay = QVBoxLayout(left_card)
        left_lay.setContentsMargins(14, 12, 14, 12)
        left_lay.setSpacing(8)

        left_lay.addWidget(_section_title("CHỌN PHÂN VÙNG"))

        self._partition_combo = QComboBox()
        self._partition_combo.addItems(["boot", "recovery", "vbmeta", "dtbo", "vendor_boot"])
        self._partition_combo.setFont(QFont("Segoe UI", 10))
        self._partition_combo.setFixedHeight(32)
        self._partition_combo.setCursor(Qt.CursorShape.PointingHandCursor)
        self._partition_combo.setStyleSheet(f"""
            QComboBox {{ background: {CARD2}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 4px; padding: 4px 10px; }}
            QComboBox:hover {{ border-color: {PURPLE}; }}
            QComboBox::drop-down {{ border: none; width: 24px; }}
            QComboBox::down-arrow {{ image: none; border-left: 4px solid transparent; border-right: 4px solid transparent; border-top: 5px solid {TEXT2}; }}
            QComboBox QAbstractItemView {{ background: {CARD}; color: {TEXT}; border: 1px solid {BORDER}; selection-background: {PURPLE}; padding: 4px; }}
        """)
        left_lay.addWidget(self._partition_combo)
        left_lay.addStretch()

        main_row.addWidget(left_card, 3)

        # RIGHT: File + Options + Progress
        right_col = QVBoxLayout()
        right_col.setSpacing(12)

        # CHỌN FILE IMG
        file_card = _card()
        file_lay = QHBoxLayout(file_card)
        file_lay.setContentsMargins(14, 12, 14, 12)
        file_lay.setSpacing(10)

        file_lay.addWidget(_section_title("CHỌN FILE IMG"))

        self._file_input = QLineEdit()
        self._file_input.setFont(QFont("Segoe UI", 10))
        self._file_input.setPlaceholderText("boot.img")
        self._file_input.setStyleSheet(f"""
            QLineEdit {{ background: {CARD2}; color: {TEXT}; border: 1px solid {BORDER}; border-radius: 4px; padding: 6px 10px; }}
            QLineEdit::placeholder {{ color: {TEXT3}; }}
        """)
        self._file_input.setFixedHeight(32)
        file_lay.addWidget(self._file_input, 1)

        browse_btn = _btn_secondary("Chọn file")
        browse_btn.setFixedHeight(32)
        browse_btn.clicked.connect(self._select_img)
        file_lay.addWidget(browse_btn)

        clear_btn = _btn_secondary("Xóa")
        clear_btn.setFixedHeight(32)
        clear_btn.clicked.connect(self._clear_file)
        file_lay.addWidget(clear_btn)

        right_col.addWidget(file_card)

        # OPTIONS + PROGRESS
        opt_prog_row = QHBoxLayout()
        opt_prog_row.setSpacing(12)

        # TÙY CHỌN
        opt_card = _card()
        opt_lay = QVBoxLayout(opt_card)
        opt_lay.setContentsMargins(14, 12, 14, 12)
        opt_lay.setSpacing(6)
        opt_lay.addWidget(_section_title("TÙY CHỌN"))

        # Row 1: Auto Reboot + Disable Verity
        cb_row1 = QHBoxLayout()
        cb_row1.setSpacing(12)
        self._opt_auto_reboot = UnicodeCheckBox("Auto Reboot", tick_color=PURPLE)
        self._opt_disable_verity = UnicodeCheckBox("Disable Verity", tick_color=PURPLE)
        self._opt_auto_reboot.setChecked(True)
        for cb in [self._opt_auto_reboot, self._opt_disable_verity]:
            cb.setFont(QFont("Segoe UI", 9))
            cb_row1.addWidget(cb)
        cb_row1.addStretch()
        opt_lay.addLayout(cb_row1)

        # Row 2: Wipe Cache + Flash Sparse Image
        cb_row2 = QHBoxLayout()
        cb_row2.setSpacing(12)
        self._opt_wipe_cache = UnicodeCheckBox("Wipe Cache", tick_color=PURPLE)
        self._opt_sparse = UnicodeCheckBox("Flash Sparse Image", tick_color=PURPLE)
        self._opt_wipe_cache.setChecked(True)
        for cb in [self._opt_wipe_cache, self._opt_sparse]:
            cb.setFont(QFont("Segoe UI", 9))
            cb_row2.addWidget(cb)
        cb_row2.addStretch()
        opt_lay.addLayout(cb_row2)

        opt_lay.addStretch()
        opt_prog_row.addWidget(opt_card, 6)

        # TIẾN TRÌNH
        prog_card = _card()
        prog_lay = QVBoxLayout(prog_card)
        prog_lay.setContentsMargins(14, 12, 14, 12)
        prog_lay.setSpacing(10)
        prog_lay.addWidget(_section_title("TIẾN TRÌNH"))

        self._prog_pct = QLabel("0%")
        self._prog_pct.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        self._prog_pct.setStyleSheet(f"color: {TEXT2};")
        self._prog_pct.setAlignment(Qt.AlignmentFlag.AlignCenter)
        prog_lay.addWidget(self._prog_pct)

        self._prog_bar = QProgressBar()
        self._prog_bar.setFixedHeight(14)
        self._prog_bar.setTextVisible(False)
        self._prog_bar.setStyleSheet(f"""
            QProgressBar {{ background: {CARD2}; border: none; border-radius: 7px; }}
            QProgressBar::chunk {{ background: {PURPLE}; border-radius: 7px; }}
        """)
        prog_lay.addWidget(self._prog_bar)

        prog_lay.addSpacing(10)

        self._flash_btn = _btn_primary("Flash", PURPLE)
        self._flash_btn.setFixedHeight(40)
        self._flash_btn.clicked.connect(self._on_flash)
        prog_lay.addWidget(self._flash_btn)

        self._stop_btn = _btn_danger("Dừng")
        self._stop_btn.setFixedHeight(40)
        self._stop_btn.setVisible(False)
        self._stop_btn.clicked.connect(self._on_stop)
        prog_lay.addWidget(self._stop_btn)

        prog_lay.addStretch()
        opt_prog_row.addWidget(prog_card, 4)

        right_col.addLayout(opt_prog_row)
        main_row.addLayout(right_col, 7)

        main.addLayout(main_row)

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

    def _select_img(self):
        partition = self._partition_combo.currentText()
        path, _ = QFileDialog.getOpenFileName(self, "Chọn file IMG", "", f"Image Files (*.img);;All Files (*)")
        if path:
            self._img_file = path
            self._file_input.setText(os.path.basename(path))
            self._log(f"Đã chọn {partition}: {os.path.basename(path)}", "success")

    def _clear_file(self):
        self._img_file = ""
        self._file_input.clear()

    def _log(self, msg, level="info"):
        colors = {"info": TEXT2, "success": GREEN, "warning": WARN, "error": RED, "system": PURPLE}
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

    def _on_stop(self):
        if hasattr(self, "_progress_timer") and self._progress_timer.isActive():
            self._progress_timer.stop()
        self._flash_btn.setVisible(True)
        self._stop_btn.setVisible(False)
        self._prog_pct.setText("Đã dừng")
        self._prog_pct.setStyleSheet(f"color: {WARN};")
        self._log("Đã dừng thao tác.", "warning")

    def _on_flash(self):
        if not self._img_file:
            self._log("Vui lòng chọn file IMG trước!", "error")
            return
        partition = self._partition_combo.currentText()
        self._flash_btn.setVisible(False)
        self._stop_btn.setVisible(True)
        self._prog_bar.setValue(0)
        self._prog_pct.setText("0%")
        self._prog_pct.setStyleSheet(f"color: {TEXT2};")
        self._log("═══════════════════════════════════", "system")
        self._log(f"Flash {partition}: {os.path.basename(self._img_file)}", "system")

        self._progress_val = 0.0
        self._progress_timer = QTimer()
        self._progress_timer.timeout.connect(self._update_progress)
        self._progress_timer.start(80)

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
