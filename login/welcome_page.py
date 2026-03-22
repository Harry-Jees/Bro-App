from PyQt6.QtCore import QEasingCurve, QPropertyAnimation, QTimer, Qt
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtWidgets import QGraphicsOpacityEffect, QLabel, QVBoxLayout

from UI.components import BlobPage, SMALL_LOGO, rounded_pixmap, title_font


class WelcomePage(BlobPage):
    def __init__(self, on_finished, parent=None):
        super().__init__("default", parent)
        self.on_finished = on_finished
        self._started = False
        self.logo_pixmap = QPixmap(str(SMALL_LOGO))
        self.init_ui()

    def init_ui(self):
        self.opacity_effect = QGraphicsOpacityEffect(self)
        self.opacity_effect.setOpacity(1.0)
        self.setGraphicsEffect(self.opacity_effect)

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(18)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_label.setStyleSheet(
            "background-color: rgba(255, 255, 255, 0.78);"
            "border: 1px solid rgba(255, 255, 255, 0.88);"
            "border-radius: 42px;"
            "padding: 14px;"
        )
        if not self.logo_pixmap.isNull():
            logo_label.setPixmap(rounded_pixmap(self.logo_pixmap, 150, 150, 46))
        layout.addWidget(logo_label, alignment=Qt.AlignmentFlag.AlignCenter)

        title = QLabel("Bro App")
        title.setFont(title_font(34))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #0F172A;")
        layout.addWidget(title)

        subtitle = QLabel("Loading your space...")
        subtitle.setFont(QFont("Segoe UI", 13, QFont.Weight.Medium))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setProperty("muted", True)
        layout.addWidget(subtitle)

        self.setLayout(layout)

    def showEvent(self, event):
        super().showEvent(event)
        if not self._started:
            self._started = True
            QTimer.singleShot(5000, self.start_fade)

    def start_fade(self):
        self.fade_animation = QPropertyAnimation(self.opacity_effect, b"opacity", self)
        self.fade_animation.setDuration(800)
        self.fade_animation.setStartValue(1.0)
        self.fade_animation.setEndValue(0.0)
        self.fade_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.fade_animation.finished.connect(self.on_finished)
        self.fade_animation.start()
