import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QStackedWidget
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt


# Global stylesheet for modern minimal design
STYLESHEET = """
    QMainWindow, QWidget {
        background-color: #FFFFFF;
    }
    
    QLineEdit {
        background-color: #E8F0FE;
        border: 1px solid #DADCE0;
        border-radius: 4px;
        padding: 8px;
        color: #202124;
        font-size: 14px;
    }
    
    QLineEdit:focus {
        border: 2px solid #4285F4;
        background-color: #FFFFFF;
    }
    
    QPushButton {
        background-color: #4285F4;
        color: #FFFFFF;
        border: none;
        border-radius: 4px;
        font-weight: bold;
        padding: 8px 24px;
        font-size: 14px;
    }
    
    QPushButton:hover {
        background-color: #3367D6;
    }
    
    QPushButton:pressed {
        background-color: #2A56C6;
    }
    
    QLabel {
        color: #202124;
    }
"""


class WelcomePage(QWidget):
    """Welcome/Hello page"""
    def __init__(self, stack_widget):
        super().__init__()
        self.stack_widget = stack_widget
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(40)
        layout.setContentsMargins(40, 40, 40, 40)

        # Bro App branding
        bro_label = QLabel("bro app")
        bro_label.setFont(QFont("Segoe UI", 56, QFont.Weight.Light))
        bro_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(bro_label)

        # Subtitle
        subtitle = QLabel("Welcome")
        subtitle.setFont(QFont("Segoe UI", 18, QFont.Weight.Light))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #5F6368;")
        layout.addWidget(subtitle)

        # Button to go to sign in
        signin_btn = QPushButton("Sign In")
        signin_btn.setFont(QFont("Segoe UI", 14, QFont.Weight.Normal))
        signin_btn.setMinimumHeight(40)
        signin_btn.setMinimumWidth(200)
        signin_btn.clicked.connect(lambda: self.stack_widget.setCurrentIndex(1))
        layout.addWidget(signin_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        layout.addStretch()
        self.setLayout(layout)


class SignInPage(QWidget):
    """Sign in page - Google-like minimal design"""
    def __init__(self, stack_widget):
        super().__init__()
        self.stack_widget = stack_widget
        self.init_ui()

    def init_ui(self):
        # Main outer layout for centering
        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(0, 0, 0, 0)
        
        # Container widget for the login card
        container = QWidget()
        container_layout = QVBoxLayout()
        container_layout.setContentsMargins(0, 0, 0, 0)
        
        # Login card
        card = QWidget()
        card.setStyleSheet("""
            QWidget {
                background-color: #FFFFFF;
                border: 1px solid #DADCE0;
                border-radius: 8px;
            }
        """)
        card.setMaximumWidth(400)
        
        card_layout = QVBoxLayout()
        card_layout.setSpacing(16)
        card_layout.setContentsMargins(40, 40, 40, 40)

        # Logo
        logo = QLabel("bro app")
        logo.setFont(QFont("Segoe UI", 32, QFont.Weight.Light))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(logo)

        # Sign in title
        title = QLabel("Sign in")
        title.setFont(QFont("Segoe UI", 24, QFont.Weight.Normal))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(title)

        # Email/Username field
        email_label = QLabel("Email or username")
        email_label.setFont(QFont("Segoe UI", 12))
        email_label.setStyleSheet("color: #202124; margin-top: 8px;")
        card_layout.addWidget(email_label)

        self.email_input = QLineEdit()
        self.email_input.setFont(QFont("Segoe UI", 14))
        self.email_input.setMinimumHeight(44)
        self.email_input.setPlaceholderText("example@gmail.com")
        card_layout.addWidget(self.email_input)

        # Password field
        password_label = QLabel("Password")
        password_label.setFont(QFont("Segoe UI", 12))
        password_label.setStyleSheet("color: #202124; margin-top: 8px;")
        card_layout.addWidget(password_label)

        self.password_input = QLineEdit()
        self.password_input.setFont(QFont("Segoe UI", 14))
        self.password_input.setMinimumHeight(44)
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        card_layout.addWidget(self.password_input)

        # Buttons layout
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(12)
        buttons_layout.setContentsMargins(0, 16, 0, 0)

        back_btn = QPushButton("Back")
        back_btn.setFont(QFont("Segoe UI", 12))
        back_btn.setMinimumHeight(40)
        back_btn.setMinimumWidth(100)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #FFFFFF;
                color: #4285F4;
                border: 1px solid #DADCE0;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #F8F9FA;
            }
        """)
        back_btn.clicked.connect(lambda: self.stack_widget.setCurrentIndex(0))
        buttons_layout.addStretch()
        buttons_layout.addWidget(back_btn)

        sign_in_btn = QPushButton("Next")
        sign_in_btn.setFont(QFont("Segoe UI", 12))
        sign_in_btn.setMinimumHeight(40)
        sign_in_btn.setMinimumWidth(100)
        sign_in_btn.clicked.connect(self.handle_signin)
        buttons_layout.addWidget(sign_in_btn)

        card_layout.addLayout(buttons_layout)
        card.setLayout(card_layout)

        # Center the card
        outer_layout.addStretch()
        
        center_layout = QHBoxLayout()
        center_layout.addStretch()
        center_layout.addWidget(card)
        center_layout.addStretch()
        
        outer_layout.addLayout(center_layout)
        outer_layout.addStretch()

        self.setLayout(outer_layout)

    def handle_signin(self):
        email = self.email_input.text()
        password = self.password_input.text()
        
        if email and password:
            print(f"Sign in attempt - Email: {email}")
            self.email_input.clear()
            self.password_input.clear()
        else:
            print("Please fill in all fields")


class BroAppWindow(QMainWindow):
    """Main application window"""
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("bro app")
        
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
    window = BroAppWindow()
    sys.exit(app.exec())