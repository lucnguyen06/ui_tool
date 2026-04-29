from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout
from PyQt6.QtGui import QFont, QPainter, QColor, QPixmap, QLinearGradient
from PyQt6.QtCore import Qt, pyqtSignal, QRectF
import os

SURFACE = "#1a1a1a"
CARD_HOVER = "#2a2a2a"
BORDER = "#2e2e2e"
ACCENT = "#ff7c1f"
ACCENT2 = "#ff6600"
TEXT = "#d0d0d0"
TEXT2 = "#888888"
SECTION_TEXT = "#666666"

# Icon colors for gradient backgrounds
ICON_COLORS = {
    "flash-fastboot": ("#FF8C00", "#FF6600"),   # Orange gradient
    "flash-edl":      ("#4A90D9", "#2E6DB4"),   # Blue gradient
    "flash-img":      ("#9B59B6", "#8E44AD"),    # Purple gradient
    "unlock-abl":     ("#F1C40F", "#F39C12"),   # Yellow gradient
    "bypass-frp":     ("#00BCD4", "#0097A7"),   # Cyan gradient
    "checkpoint":     ("#4A90D9", "#2E6DB4"),    # Blue gradient
    "get-log":        ("#00d4aa", "#00a080"),    # Green gradient
    "driver":         ("#95A5A6", "#7F8C8D"),    # Gray gradient
    "getprop":        ("#34495E", "#2C3E50"),    # Dark blue gradient
    "settings":       ("#34495E", "#2C3E50"),    # Dark blue gradient
    "about":          ("#9B9B9B", "#6B6B6B"),   # Light gray gradient
}

# Icon emoji symbols
ICON_SYMBOLS = {
    "flash-fastboot": "⚡",
    "flash-edl":     "🛡",
    "flash-img":     "📁",
    "unlock-abl":   "🔓",
    "bypass-frp":   "🔐",
    "checkpoint":    "🚩",
    "get-log":       "📋",
    "driver":        "🔧",
    "getprop":       "⚙",
    "settings":      "⚙",
    "about":         "ℹ",
}

# Cache for generated icon pixmaps
_icon_cache = {}


def _get_gradient_icon(key, size=20):
    """Get or generate a gradient icon pixmap."""
    if key not in _icon_cache:
        start_color, end_color = ICON_COLORS.get(key, ("#888888", "#666666"))
        symbol = ICON_SYMBOLS.get(key, "?")

        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw rounded rectangle with gradient
        gradient = QLinearGradient(0, 0, size, size)
        gradient.setColorAt(0, QColor(start_color))
        gradient.setColorAt(1, QColor(end_color))

        painter.setBrush(gradient)
        painter.setPen(Qt.PenStyle.NoPen)
        rect = QRectF(0, 0, size, size)
        painter.drawRoundedRect(rect, 4, 4)

        # Draw text
        painter.setPen(QColor(255, 255, 255))
        font = QFont("Segoe UI Emoji", int(size * 0.55))
        painter.setFont(font)
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, symbol)

        painter.end()
        _icon_cache[key] = pixmap

    return _icon_cache[key]


class SidebarItem(QWidget):
    clicked_ = pyqtSignal(str)

    def __init__(self, key, label, icon_key=None, is_active=False):
        super().__init__()
        self.key = key
        self._label = label
        self._icon_key = icon_key or key
        self._active = is_active
        self._hover = False
        self.setFixedHeight(36)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        # Gradient icon label
        self._icon_lbl = QLabel()
        self._icon_lbl.setFixedSize(20, 20)
        self._icon_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._icon_lbl.setStyleSheet("background: transparent; border: none;")
        self._update_icon()

        self._lbl = QLabel(label)
        self._lbl.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

        row = QHBoxLayout(self)
        row.setContentsMargins(12, 0, 12, 0)
        row.setSpacing(10)
        row.addWidget(self._icon_lbl)
        row.addWidget(self._lbl)
        row.addStretch()

        self._update_style()

    def _update_icon(self):
        """Update the icon pixmap."""
        pixmap = _get_gradient_icon(self._icon_key, 20)
        self._icon_lbl.setPixmap(pixmap)

    def _update_style(self):
        if self._active:
            bg = ACCENT
            fg = "#ffffff"
            fw = QFont.Weight.Bold
        elif self._hover:
            bg = CARD_HOVER
            fg = TEXT
            fw = QFont.Weight.Normal
        else:
            bg = "transparent"
            fg = TEXT2
            fw = QFont.Weight.Normal

        self.setStyleSheet(f"background: {bg}; border: none;")
        self._lbl.setStyleSheet(f"background: transparent; color: {fg}; border: none;")
        self._lbl.setFont(QFont("Segoe UI", 11, fw))

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        r = self.rect()

        if self._active:
            painter.fillRect(r, QColor(ACCENT))
            painter.fillRect(QRectF(0, 6, 3, r.height() - 12).toRect(), QColor(ACCENT2))
        elif self._hover:
            painter.fillRect(r, QColor(CARD_HOVER))

    def enterEvent(self, event):
        self._hover = True
        self._update_style()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hover = False
        self._update_style()
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        self.clicked_.emit(self.key)
        super().mousePressEvent(event)

    def setActive(self, active):
        self._active = active
        self._update_style()
        self.update()


class SidebarSectionHeader(QWidget):
    def __init__(self, text):
        super().__init__()
        self.setFixedHeight(28)
        lbl = QLabel(text, self)
        lbl.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        lbl.setStyleSheet(f"background: transparent; color: {SECTION_TEXT}; border: none; letter-spacing: 0.5px;")
        lbl.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        row = QHBoxLayout(self)
        row.setContentsMargins(12, 0, 12, 0)
        row.setSpacing(0)
        row.addWidget(lbl)


class Sidebar(QWidget):
    selectionChanged = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self._active = "flash-fastboot"
        self._nav_items = {}
        self._build_ui()

    def _build_ui(self):
        self.setFixedWidth(180)
        self.setStyleSheet(f"background: {SURFACE}; border-right: 1px solid {BORDER};")

        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 8, 0, 8)
        lay.setSpacing(0)

        # ─── TOOLS SECTION ───
        lay.addWidget(SidebarSectionHeader("CÔNG CỤ"))

        nav_tools = [
            ("flash-fastboot", "Flash ROM",      "flash-fastboot"),
            ("flash-edl",     "Flash EDL",       "flash-edl"),
            ("flash-img",     "Flash IMG",        "flash-img"),
            ("unlock-abl",    "Unlock ABL",      "unlock-abl"),
            ("bypass-frp",   "Bypass FRP",       "bypass-frp"),
        ]
        for key, label, icon_key in nav_tools:
            item = SidebarItem(key, label, icon_key)
            item.clicked_.connect(self._on_click)
            item.setActive(key == self._active)
            lay.addWidget(item)
            self._nav_items[key] = item

        # ─── SYSTEM SECTION ───
        lay.addSpacing(8)
        lay.addWidget(SidebarSectionHeader("HỆ THỐNG"))

        nav_system = [
            ("driver",      "Driver",      "driver"),
            ("settings",    "Settings",    "settings"),
            ("about",       "About",       "about"),
        ]
        for key, label, icon_key in nav_system:
            item = SidebarItem(key, label, icon_key)
            item.clicked_.connect(self._on_click)
            item.setActive(key == self._active)
            lay.addWidget(item)
            self._nav_items[key] = item

        lay.addStretch()

    def _on_click(self, key):
        if key == self._active:
            return
        self._nav_items[self._active].setActive(False)
        self._active = key
        self._nav_items[key].setActive(True)
        self.selectionChanged.emit(key)

    def activeKey(self):
        return self._active
