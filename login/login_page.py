from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QSizePolicy, QVBoxLayout, QWidget

from UI.components import BlobPage, LARGE_LOGO, RippleButton, build_corner_logo, rounded_pixmap, title_font

TEST_USERS = {
    "bro": "bro",
    "buddy": "buddy",
    "dude": "dude",
}


class LoginPage(BlobPage):
    def __init__(self, open_page, open_create_account_page, parent=None):
        super().__init__("default", parent)
        self.open_page = open_page
        self.open_create_account_page = open_create_account_page
        self.background_pixmap = QPixmap(str(LARGE_LOGO))
        self.init_ui()

    def init_ui(self):
        page_layout = QVBoxLayout()
        page_layout.setContentsMargins(40, 24, 40, 32)
        page_layout.setSpacing(14)

        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        top_row.addWidget(build_corner_logo(), alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        top_row.addStretch()
        page_layout.addLayout(top_row)

        outer_layout = QHBoxLayout()
        outer_layout.setContentsMargins(0, 0, 0, 0)
        outer_layout.setSpacing(28)

        left_panel = QWidget()
        left_panel.setObjectName("artCard")
        left_panel.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        left_layout = QVBoxLayout()
        left_layout.setContentsMargins(32, 30, 32, 30)
        left_layout.setSpacing(10)
        left_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        welcome_title = QLabel("Welcome to Bro App")
        welcome_title.setFont(title_font(32))
        welcome_title.setStyleSheet("color: #0F172A;")
        left_layout.addWidget(welcome_title)

        welcome_subtitle = QLabel("Login to continue")
        welcome_subtitle.setFont(QFont("Segoe UI", 15, QFont.Weight.Medium))
        welcome_subtitle.setProperty("muted", True)
        left_layout.addWidget(welcome_subtitle)

        left_layout.addSpacing(10)
        left_layout.addStretch()

        art_label = QLabel()
        art_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        art_label.setScaledContents(False)
        art_label.setMinimumSize(320, 320)
        art_label.setStyleSheet(
            "background-color: rgba(255, 255, 255, 0.62);"
            "border: 1px solid rgba(255, 255, 255, 0.82);"
            "border-radius: 38px;"
            "padding: 18px;"
        )

        if not self.background_pixmap.isNull():
            art_label.setPixmap(rounded_pixmap(self.background_pixmap, 500, 500, 34))

        left_layout.addWidget(art_label, alignment=Qt.AlignmentFlag.AlignCenter)
        left_layout.addStretch()
        left_panel.setLayout(left_layout)

        right_panel = QWidget()
        right_panel.setObjectName("glassCard")
        right_panel.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        right_layout = QVBoxLayout()
        right_layout.setContentsMargins(34, 32, 34, 32)
        right_layout.setSpacing(10)

        form_title = QLabel("Login to Bro App")
        form_title.setFont(title_font(28))
        form_title.setStyleSheet("color: #0F172A;")
        right_layout.addWidget(form_title)

        form_subtitle = QLabel("Use the test usernames `bro`, `buddy`, or `dude`.")
        form_subtitle.setFont(QFont("Segoe UI", 12))
        form_subtitle.setProperty("muted", True)
        form_subtitle.setWordWrap(True)
        right_layout.addWidget(form_subtitle)

        self.status_label = QLabel("")
        self.status_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Medium))
        self.status_label.setWordWrap(True)
        self.status_label.hide()
        right_layout.addWidget(self.status_label)

        form_fields = QWidget()
        form_fields_layout = QVBoxLayout(form_fields)
        form_fields_layout.setContentsMargins(0, 8, 0, 0)
        form_fields_layout.setSpacing(8)

        username_label = QLabel("Username")
        username_label.setFont(QFont("Segoe UI", 12))
        username_label.setProperty("section", True)
        form_fields_layout.addWidget(username_label)

        self.username_input = QLineEdit()
        self.username_input.setFont(QFont("Segoe UI", 14))
        self.username_input.setMinimumHeight(48)
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.returnPressed.connect(self.password_input_focus)
        form_fields_layout.addWidget(self.username_input)

        password_label = QLabel("Password")
        password_label.setFont(QFont("Segoe UI", 12))
        password_label.setProperty("section", True)
        form_fields_layout.addWidget(password_label)

        self.password_input = QLineEdit()
        self.password_input.setFont(QFont("Segoe UI", 14))
        self.password_input.setMinimumHeight(48)
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.returnPressed.connect(self.handle_login)
        form_fields_layout.addWidget(self.password_input)

        right_layout.addWidget(form_fields)
        right_layout.addStretch(1)

        actions = QWidget()
        actions_layout = QVBoxLayout(actions)
        actions_layout.setContentsMargins(0, 4, 0, 0)
        actions_layout.setSpacing(8)

        self.login_button = RippleButton("Login", ripple_color="#93C5FD")
        self.login_button.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        self.login_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_button.setMinimumHeight(48)
        self.login_button.clicked.connect(self.handle_login)
        actions_layout.addWidget(self.login_button)

        create_account_button = RippleButton("Create New Account", ripple_color="#60A5FA")
        create_account_button.setProperty("variant", "secondary")
        create_account_button.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        create_account_button.setCursor(Qt.CursorShape.PointingHandCursor)
        create_account_button.setMinimumHeight(46)
        create_account_button.clicked.connect(self.open_create_account_page)
        actions_layout.addWidget(create_account_button)

        right_layout.addWidget(actions)

        right_panel.setLayout(right_layout)
        right_panel.setMaximumWidth(440)
        right_panel.setMinimumWidth(320)

        outer_layout.addWidget(left_panel, 7)
        outer_layout.addWidget(right_panel, 5, alignment=Qt.AlignmentFlag.AlignVCenter)
        page_layout.addLayout(outer_layout)
        self.setLayout(page_layout)

    def set_status(self, text, status):
        self.status_label.setText(text)
        self.status_label.setProperty("status", status)
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)
        self.status_label.show()

    def clear_status(self):
        self.status_label.hide()
        self.status_label.setText("")

    def password_input_focus(self):
        self.password_input.setFocus()

    def reset_form(self):
        self.username_input.clear()
        self.password_input.clear()
        self.clear_status()

    def showEvent(self, event):
        super().showEvent(event)
        self.username_input.setFocus()

    def handle_login(self):
        username = self.username_input.text().strip().lower()
        password = self.password_input.text().strip()

        if not username or not password:
            self.set_status("Enter both username and password to continue.", "error")
            return

        role_page_name = TEST_USERS.get(username)
        if role_page_name is None:
            self.set_status("Unknown test user. Try `bro`, `buddy`, or `dude`.", "error")
            return

        self.reset_form()
        self.open_page(role_page_name)
