from pathlib import Path

from PyQt6.QtCore import QEasingCurve, QPointF, QRectF, Qt, QVariantAnimation
from PyQt6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap
from PyQt6.QtWidgets import QLabel, QPushButton, QWidget

ROOT_DIR = Path(__file__).resolve().parent.parent
SMALL_LOGO = ROOT_DIR / "Assets" / "images" / "image.png"
LARGE_LOGO = ROOT_DIR / "Assets" / "images" / "logo big.png"


def translucent(color_code: str, alpha: float) -> QColor:
    color = QColor(color_code)
    color.setAlphaF(alpha)
    return color


def rounded_pixmap(source: QPixmap, width: int, height: int, radius: int) -> QPixmap:
    if source.isNull():
        return QPixmap()

    scaled = source.scaled(
        width,
        height,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation,
    )
    rounded = QPixmap(width, height)
    rounded.fill(Qt.GlobalColor.transparent)

    painter = QPainter(rounded)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    path = QPainterPath()
    path.addRoundedRect(0, 0, width, height, radius, radius)
    painter.setClipPath(path)
    x = (width - scaled.width()) // 2
    y = (height - scaled.height()) // 2
    painter.drawPixmap(x, y, scaled)
    painter.end()
    return rounded


class BlobPage(QWidget):
    def __init__(self, theme="default", parent=None):
        super().__init__(parent)
        self.theme = theme
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(self.rect())

        gradient = QLinearGradient(rect.topLeft(), rect.bottomRight())
        gradient.setColorAt(0.0, QColor("#F8FBFF"))
        gradient.setColorAt(0.5, QColor("#F4F7FD"))
        gradient.setColorAt(1.0, QColor("#FFFFFF"))
        painter.fillRect(rect, gradient)
        painter.setPen(Qt.PenStyle.NoPen)

        wave_color = QColor("#0F62FE")
        wave_highlight = QColor("#3C86FF")
        wave_highlight.setAlpha(170)

        self._paint_corner_wave(
            painter,
            rect,
            anchor="top_left",
            base_color=wave_color,
            overlay_color=wave_highlight,
        )
        self._paint_corner_wave(
            painter,
            rect,
            anchor="bottom_right",
            base_color=wave_color,
            overlay_color=wave_highlight,
        )
        painter.end()

    def _paint_corner_wave(self, painter, rect, anchor, base_color, overlay_color, scale=1.0):
        width = rect.width()
        height = rect.height()

        if anchor == "top_left":
            main = QPainterPath()
            main.moveTo(rect.left(), rect.top())
            main.lineTo(rect.left() + width * 0.46 * scale, rect.top())
            main.cubicTo(
                rect.left() + width * 0.39 * scale,
                rect.top() + height * 0.08 * scale,
                rect.left() + width * 0.22 * scale,
                rect.top() + height * 0.26 * scale,
                rect.left(),
                rect.top() + height * 0.42 * scale,
            )
            main.closeSubpath()
            painter.fillPath(main, base_color)

            overlay = QPainterPath()
            overlay.moveTo(rect.left(), rect.top() + height * 0.11 * scale)
            overlay.cubicTo(
                rect.left() + width * 0.12 * scale,
                rect.top() + height * 0.03 * scale,
                rect.left() + width * 0.24 * scale,
                rect.top() + height * 0.19 * scale,
                rect.left() + width * 0.35 * scale,
                rect.top() + height * 0.09 * scale,
            )
            overlay.lineTo(rect.left() + width * 0.24 * scale, rect.top() + height * 0.29 * scale)
            overlay.cubicTo(
                rect.left() + width * 0.15 * scale,
                rect.top() + height * 0.38 * scale,
                rect.left() + width * 0.08 * scale,
                rect.top() + height * 0.45 * scale,
                rect.left(),
                rect.top() + height * 0.49 * scale,
            )
            overlay.lineTo(rect.left(), rect.top() + height * 0.11 * scale)
            painter.fillPath(overlay, overlay_color)

        elif anchor == "bottom_right":
            main = QPainterPath()
            main.moveTo(rect.right(), rect.bottom())
            main.lineTo(rect.right() - width * 0.46 * scale, rect.bottom())
            main.cubicTo(
                rect.right() - width * 0.38 * scale,
                rect.bottom() - height * 0.08 * scale,
                rect.right() - width * 0.18 * scale,
                rect.bottom() - height * 0.22 * scale,
                rect.right(),
                rect.bottom() - height * 0.4 * scale,
            )
            main.closeSubpath()
            painter.fillPath(main, base_color)

            overlay = QPainterPath()
            overlay.moveTo(rect.right() - width * 0.06 * scale, rect.bottom())
            overlay.cubicTo(
                rect.right() - width * 0.12 * scale,
                rect.bottom() - height * 0.05 * scale,
                rect.right() - width * 0.24 * scale,
                rect.bottom() - height * 0.16 * scale,
                rect.right() - width * 0.37 * scale,
                rect.bottom() - height * 0.09 * scale,
            )
            overlay.lineTo(rect.right() - width * 0.23 * scale, rect.bottom() - height * 0.27 * scale)
            overlay.cubicTo(
                rect.right() - width * 0.14 * scale,
                rect.bottom() - height * 0.32 * scale,
                rect.right() - width * 0.06 * scale,
                rect.bottom() - height * 0.25 * scale,
                rect.right(),
                rect.bottom() - height * 0.18 * scale,
            )
            overlay.lineTo(rect.right(), rect.bottom())
            painter.fillPath(overlay, overlay_color)


class RippleButton(QPushButton):
    def __init__(self, *args, ripple_color="#93C5FD", **kwargs):
        super().__init__(*args, **kwargs)
        self.ripple_color = QColor(ripple_color)
        self.ripples = []

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.start_ripple(event.position())
        super().mousePressEvent(event)

    def start_ripple(self, position):
        max_radius = max(self.width(), self.height()) * 1.2
        ripple = {"center": position, "radius": 0.0, "opacity": 0.28}
        self.ripples.append(ripple)

        animation = QVariantAnimation(self)
        animation.setDuration(420)
        animation.setStartValue(0.0)
        animation.setEndValue(max_radius)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)

        def update_ripple(value):
            ripple["radius"] = float(value)
            progress = min(1.0, float(value) / max_radius) if max_radius else 1.0
            ripple["opacity"] = max(0.0, 0.28 * (1.0 - progress))
            self.update()

        def finish_ripple():
            if ripple in self.ripples:
                self.ripples.remove(ripple)
            animation.deleteLater()
            self.update()

        animation.valueChanged.connect(update_ripple)
        animation.finished.connect(finish_ripple)
        animation.start()
        ripple["animation"] = animation

    def paintEvent(self, event):
        super().paintEvent(event)
        if not self.ripples:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        clip = QPainterPath()
        clip.addRoundedRect(QRectF(self.rect()), 18, 18)
        painter.setClipPath(clip)
        painter.setPen(Qt.PenStyle.NoPen)

        for ripple in self.ripples:
            color = QColor(self.ripple_color)
            color.setAlphaF(ripple["opacity"])
            painter.setBrush(color)
            center = QPointF(ripple["center"])
            radius = ripple["radius"]
            painter.drawEllipse(QRectF(
                center.x() - radius,
                center.y() - radius,
                radius * 2,
                radius * 2,
            ))

        painter.end()


def title_font(size: int, weight=QFont.Weight.Bold) -> QFont:
    return QFont("Segoe UI", size, weight)


def build_corner_logo(size: int = 64, parent=None) -> QLabel:
    logo_label = QLabel(parent)
    logo_label.setFixedSize(size, size)
    logo_label.setStyleSheet(
        "background-color: rgba(255, 255, 255, 0.82);"
        "border: 1px solid rgba(255, 255, 255, 0.88);"
        f"border-radius: {size // 2}px;"
        "padding: 7px;"
    )
    pixmap = QPixmap(str(SMALL_LOGO))
    if not pixmap.isNull():
        inner_size = max(32, size - 14)
        logo_label.setPixmap(rounded_pixmap(pixmap, inner_size, inner_size, inner_size // 2))
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    return logo_label
