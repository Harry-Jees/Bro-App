import sys
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QStackedWidget
)
from PyQt6.QtGui import QColor, QFont, QPainter, QPainterPath, QPixmap
from PyQt6.QtCore import QEasingCurve, QPointF, QRectF, Qt, QVariantAnimation

SMALL_LOGO = Path(__file__).with_name("image.png")
LARGE_LOGO = Path(__file__).with_name("logo big.png")

ROLE_DESCRIPTIONS = {
    "Buddy": "A warm, friendly sign-in for a relaxed start.",
    "Bro": "The standard Bro App sign-in for everyday use.",
    "Dude": "A casual sign-in flow with the same core access.",
}


# Global stylesheet for a simpler, more consistent color system
STYLESHEET = """
    QMainWindow, QWidget {
        background-color: #FFFFFF;
        color: #12304F;
    }
    
    QLineEdit {
        background-color: rgba(255, 255, 255, 0.96);
        border: 1px solid #BFDBFE;
        border-radius: 12px;
        padding: 12px 14px;
        color: #111827;
        font-size: 14px;
        font-weight: 500;
    }
    
    QLineEdit:focus {
        background-color: #FFFFFF;
        border: 1px solid #60A5FA;
    }
    
    QPushButton {
        background-color: #2563EB;
        color: #FFFFFF;
        border: none;
        border-radius: 14px;
        font-weight: bold;
        padding: 11px 28px;
        font-size: 14px;
    }
    
    QPushButton:hover {
        background-color: #1D4ED8;
    }
    
    QPushButton:pressed {
        background-color: #1E40AF;
    }
    
    QLabel {
        color: #1F2937;
        font-weight: 500;
    }

    QLabel[muted="true"] {
        color: #55708D;
    }

    QWidget#welcomeCard, QWidget#signinCard {
        background-color: #FFFFFF;
        border: 1px solid rgba(147, 197, 253, 0.75);
        border-radius: 28px;
    }

    QWidget#artPanel {
        background-color: qlineargradient(
            x1: 0, y1: 0, x2: 1, y2: 1,
            stop: 0 #FFFFFF, stop: 1 #F8FBFF
        );
        border: 1px solid rgba(147, 197, 253, 0.75);
        border-radius: 28px;
    }

    QPushButton[variant="secondary"] {
        background-color: #E0EEFF;
        color: #1D4ED8;
        border: 1px solid #BFDBFE;
    }

    QPushButton[variant="secondary"]:hover {
        background-color: #CFE5FF;
    }

    QPushButton[variant="secondary"]:pressed {
        background-color: #B8D8FF;
    }

    QPushButton[variant="role"] {
        background-color: #FFFFFF;
        color: #0F172A;
        border: 1px solid #BFDBFE;
        text-align: center;
        padding: 12px 20px;
    }

    QPushButton[variant="role"]:hover {
        background-color: #DCEEFF;
        border: 1px solid #60A5FA;
    }

    QPushButton[variant="role"]:pressed {
        background-color: #BFDBFE;
    }

"""


def rounded_pixmap(source: QPixmap, size: int, radius: int) -> QPixmap:
    if source.isNull():
        return QPixmap()

    scaled = source.scaled(
        size,
        size,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation,
    )
    rounded = QPixmap(size, size)
    rounded.fill(Qt.GlobalColor.transparent)

    painter = QPainter(rounded)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    path = QPainterPath()
    path.addRoundedRect(0, 0, size, size, radius, radius)
    painter.setClipPath(path)
    x = (size - scaled.width()) // 2
    y = (size - scaled.height()) // 2
    painter.drawPixmap(x, y, scaled)
    painter.end()
    return rounded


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
        clip.addRoundedRect(QRectF(self.rect()), 14, 14)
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


class WelcomePage(QWidget):
    """Welcome/Hello page"""
    def __init__(self, stack_widget):
        super().__init__()
        self.stack_widget = stack_widget
        self.brand_pixmap = QPixmap(str(SMALL_LOGO))
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(24)
        layout.setContentsMargins(40, 40, 40, 40)

        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)

        image_label = QLabel()
        image_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        if not self.brand_pixmap.isNull():
            image_label.setPixmap(rounded_pixmap(self.brand_pixmap, 150, 28))
        top_row.addWidget(image_label, alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        top_row.addStretch()
        layout.addLayout(top_row)

        center_row = QHBoxLayout()
        center_row.addStretch()

        card = QWidget()
        card.setObjectName("welcomeCard")
        card.setMinimumWidth(760)
        card.setMaximumWidth(840)
        card_layout = QVBoxLayout()
        card_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.setSpacing(16)
        card_layout.setContentsMargins(56, 48, 56, 48)

        bro_label = QLabel("Bro App")
        bro_label.setFont(QFont("Segoe UI", 56, QFont.Weight.Bold))
        bro_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        bro_label.setWordWrap(False)
        bro_label.setMinimumWidth(640)
        bro_label.setStyleSheet("color: #0F172A; letter-spacing: 1px;")
        card_layout.addWidget(bro_label)

        subtitle = QLabel("Welcome")
        subtitle.setFont(QFont("Segoe UI", 18, QFont.Weight.Normal))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setProperty("muted", True)
        card_layout.addWidget(subtitle)

        helper = QLabel("Choose how you want to sign in")
        helper.setFont(QFont("Segoe UI", 13))
        helper.setAlignment(Qt.AlignmentFlag.AlignCenter)
        helper.setProperty("muted", True)
        card_layout.addWidget(helper)

        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(14)
        buttons_row.setContentsMargins(0, 10, 0, 0)
        buttons_row.addStretch()

        for role in ("Buddy", "Bro", "Dude"):
            role_btn = RippleButton(role)
            role_btn.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
            role_btn.setProperty("variant", "role")
            role_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            role_btn.setFixedHeight(48)
            role_btn.setMinimumWidth(150)
            role_btn.setMaximumWidth(170)
            role_btn.clicked.connect(lambda checked=False, selected=role: self.open_signin(selected))
            role_btn.setToolTip(ROLE_DESCRIPTIONS[role])
            buttons_row.addWidget(role_btn)

        buttons_row.addStretch()
        card_layout.addLayout(buttons_row)

        card.setLayout(card_layout)
        center_row.addWidget(card)
        center_row.addStretch()
        layout.addStretch()
        layout.addLayout(center_row)
        layout.addStretch()
        self.setLayout(layout)

    def open_signin(self, role):
        signin_page = self.stack_widget.widget(1)
        if hasattr(signin_page, "set_role"):
            signin_page.set_role(role)
        self.stack_widget.setCurrentIndex(1)


class SignInPage(QWidget):
    """Sign in page - Google-like minimal design"""
    def __init__(self, stack_widget):
        super().__init__()
        self.stack_widget = stack_widget
        self.background_pixmap = QPixmap(str(LARGE_LOGO))
        self.selected_role = "Bro"
        self.init_ui()

    def init_ui(self):
        self.setObjectName("signinPage")
        self.setStyleSheet("#signinPage { background-color: #FFFFFF; }")

        outer_layout = QHBoxLayout()
        outer_layout.setContentsMargins(56, 40, 56, 40)
        outer_layout.setSpacing(40)

        left_panel = QWidget()
        left_layout = QVBoxLayout()
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(0)
        left_layout.addStretch()
        
        card = QWidget()
        card.setObjectName("signinCard")
        card.setMaximumWidth(420)
        card.setMinimumWidth(360)
        
        card_layout = QVBoxLayout()
        card_layout.setSpacing(16)
        card_layout.setContentsMargins(40, 40, 40, 40)

        logo = QLabel("Bro App")
        logo.setFont(QFont("Segoe UI", 42, QFont.Weight.Bold))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setStyleSheet("color: #0F172A; letter-spacing: 1px;")
        card_layout.addWidget(logo)

        self.title = QLabel()
        self.title.setFont(QFont("Segoe UI", 24, QFont.Weight.Normal))
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setStyleSheet("color: #111827;")
        card_layout.addWidget(self.title)

        self.message = QLabel()
        self.message.setFont(QFont("Segoe UI", 12))
        self.message.setWordWrap(True)
        self.message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.message.setProperty("muted", True)
        card_layout.addWidget(self.message)

        self.email_label = QLabel()
        self.email_label.setFont(QFont("Segoe UI", 12))
        self.email_label.setStyleSheet("color: #475569; margin-top: 8px;")
        card_layout.addWidget(self.email_label)

        self.email_input = QLineEdit()
        self.email_input.setFont(QFont("Segoe UI", 14))
        self.email_input.setMinimumHeight(44)
        self.email_input.setPlaceholderText("Enter your email or username")
        card_layout.addWidget(self.email_input)

        self.password_label = QLabel()
        self.password_label.setFont(QFont("Segoe UI", 12))
        self.password_label.setStyleSheet("color: #475569; margin-top: 8px;")
        card_layout.addWidget(self.password_label)

        self.password_input = QLineEdit()
        self.password_input.setFont(QFont("Segoe UI", 14))
        self.password_input.setMinimumHeight(44)
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        card_layout.addWidget(self.password_input)

        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(12)
        buttons_layout.setContentsMargins(0, 16, 0, 0)

        back_btn = RippleButton("Change Role", ripple_color="#60A5FA")
        back_btn.setFont(QFont("Segoe UI", 12))
        back_btn.setMinimumHeight(40)
        back_btn.setMinimumWidth(132)
        back_btn.setProperty("variant", "secondary")
        back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        back_btn.clicked.connect(lambda: self.stack_widget.setCurrentIndex(0))
        buttons_layout.addStretch()
        buttons_layout.addWidget(back_btn)

        self.sign_in_btn = RippleButton(ripple_color="#93C5FD")
        self.sign_in_btn.setFont(QFont("Segoe UI", 12))
        self.sign_in_btn.setMinimumHeight(40)
        self.sign_in_btn.setMinimumWidth(100)
        self.sign_in_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.sign_in_btn.clicked.connect(self.handle_signin)
        buttons_layout.addWidget(self.sign_in_btn)

        card_layout.addLayout(buttons_layout)
        card.setLayout(card_layout)
        left_layout.addWidget(card, alignment=Qt.AlignmentFlag.AlignLeft)
        left_layout.addStretch()
        left_panel.setLayout(left_layout)

        art_panel = QWidget()
        art_panel.setObjectName("artPanel")
        art_panel.setMinimumWidth(420)

        art_layout = QVBoxLayout()
        art_layout.setContentsMargins(32, 32, 32, 32)
        art_layout.setSpacing(18)
        art_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        art_label = QLabel()
        art_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        art_label.setScaledContents(False)
        art_label.setStyleSheet(
            "background-color: rgba(255, 255, 255, 0.88);"
            "border: 1px solid rgba(191, 219, 254, 0.95);"
            "border-radius: 32px;"
            "padding: 18px;"
        )

        if not self.background_pixmap.isNull():
            scaled = self.background_pixmap.scaled(
                620,
                620,
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation,
            )
            art_label.setPixmap(rounded_pixmap(scaled, 620, 26))

        art_layout.addWidget(art_label, alignment=Qt.AlignmentFlag.AlignCenter)

        art_panel.setLayout(art_layout)

        outer_layout.addWidget(left_panel, 5)
        outer_layout.addWidget(art_panel, 6)

        self.setLayout(outer_layout)
        self.set_role(self.selected_role)

    def set_role(self, role):
        self.selected_role = role
        self.title.setText(f"Sign In as {role}")
        self.message.setText(ROLE_DESCRIPTIONS[role])
        self.email_label.setText("Email or Username")
        self.email_input.setPlaceholderText(f"Enter your {role.lower()} email or username")
        self.password_label.setText("Password")
        self.password_input.setPlaceholderText(f"Enter your {role.lower()} password")
        self.sign_in_btn.setText(f"Continue as {role}")
        self.email_input.clear()
        self.password_input.clear()

    def handle_signin(self):
        email = self.email_input.text()
        password = self.password_input.text()
        
        if email and password:
            print(f"{self.selected_role} sign-in attempt - Email: {email}")
            self.email_input.clear()
            self.password_input.clear()
        else:
            print(f"Please fill in all {self.selected_role.lower()} sign-in fields.")


class BroAppWindow(QMainWindow):
    """Main application window"""
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Bro App")
        
        # Create stacked widget for pages
        self.stack = QStackedWidget()
        
        # Add pages
        self.welcome_page = WelcomePage(self.stack)
        self.signin_page = SignInPage(self.stack)
        
        self.stack.addWidget(self.welcome_page)
        self.stack.addWidget(self.signin_page)
        
        self.setCentralWidget(self.stack)
        
        # Set window size (like Chrome/Edge)
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(800, 600)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLESHEET)
    window = BroAppWindow()
    window.showMaximized()
    sys.exit(app.exec())
