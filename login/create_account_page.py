from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QSizePolicy, QVBoxLayout, QWidget

from UI.components import BlobPage, RippleButton, build_corner_logo, title_font


class CreateAccountPage(BlobPage):
    def __init__(self, on_back, parent=None):
        super().__init__("default", parent)
        self.on_back = on_back
        self.selected_account_type = "Bro"
        self.init_ui()

    def init_ui(self):
        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(72, 8, 72, 20)
        outer_layout.setSpacing(6)
        outer_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        top_row = QHBoxLayout()
        top_row.addWidget(build_corner_logo(), alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        top_row.addSpacing(12)
        top_row.addStretch()

        back_button = RippleButton("Back to Login", ripple_color="#60A5FA")
        back_button.setProperty("variant", "secondary")
        back_button.setCursor(Qt.CursorShape.PointingHandCursor)
        back_button.setMinimumHeight(44)
        back_button.clicked.connect(self.on_back)
        top_row.addWidget(back_button)
        outer_layout.addLayout(top_row)

        card = QWidget()
        card.setObjectName("glassCard")
        card.setMaximumWidth(660)
        card.setMinimumWidth(540)
        card.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(48, 34, 48, 34)
        card_layout.setSpacing(8)

        title = QLabel("Create New Account")
        title.setFont(title_font(28))
        title.setStyleSheet("color: #0F172A;")
        card_layout.addWidget(title)

        subtitle = QLabel("Set up a new profile with your basic details.")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setProperty("muted", True)
        subtitle.setWordWrap(True)
        card_layout.addWidget(subtitle)

        card_layout.addSpacing(2)

        self.status_label = QLabel("")
        self.status_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Medium))
        self.status_label.setWordWrap(True)
        self.status_label.hide()
        card_layout.addWidget(self.status_label)

        fields_wrap = QWidget()
        fields_layout = QVBoxLayout(fields_wrap)
        fields_layout.setContentsMargins(0, 2, 0, 0)
        fields_layout.setSpacing(8)

        self.email_input = self._add_field(fields_layout, "Email", "Enter your email")
        self.phone_input = self._add_field(fields_layout, "Phone No", "Enter your phone number")
        self.username_input = self._add_field(fields_layout, "User Name", "Choose a username")
        card_layout.addWidget(fields_wrap)

        card_layout.addSpacing(2)

        choice_label = QLabel("Choose Account Type")
        choice_label.setFont(QFont("Segoe UI", 12))
        choice_label.setProperty("section", True)
        card_layout.addWidget(choice_label)

        choice_row = QHBoxLayout()
        choice_row.setSpacing(12)
        choice_row.setContentsMargins(0, 0, 0, 0)

        self.bro_button = RippleButton("Bro", ripple_color="#93C5FD")
        self.buddy_button = RippleButton("Buddy", ripple_color="#93C5FD")

        for button, role in ((self.bro_button, "Bro"), (self.buddy_button, "Buddy")):
            button.setProperty("variant", "choice")
            button.setProperty("selected", "true" if role == self.selected_account_type else "false")
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setMinimumHeight(44)
            button.setMinimumWidth(0)
            button.clicked.connect(lambda checked=False, selected=role: self.select_account_type(selected))
            choice_row.addWidget(button)

        card_layout.addLayout(choice_row)

        card_layout.addSpacing(6)

        create_button = RippleButton("Create Account", ripple_color="#93C5FD")
        create_button.setCursor(Qt.CursorShape.PointingHandCursor)
        create_button.setMinimumHeight(48)
        create_button.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        create_button.clicked.connect(self.handle_create_account)
        card_layout.addWidget(create_button)

        card.setLayout(card_layout)
        outer_layout.addWidget(card, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        outer_layout.addStretch()
        self.setLayout(outer_layout)

        self.email_input.returnPressed.connect(self.phone_input.setFocus)
        self.phone_input.returnPressed.connect(self.username_input.setFocus)
        self.username_input.returnPressed.connect(self.handle_create_account)

    def _add_field(self, layout, label_text, placeholder):
        group = QWidget()
        group_layout = QVBoxLayout(group)
        group_layout.setContentsMargins(0, 0, 0, 0)
        group_layout.setSpacing(6)

        label = QLabel(label_text)
        label.setFont(QFont("Segoe UI", 12))
        label.setProperty("section", True)
        group_layout.addWidget(label)

        field = QLineEdit()
        field.setFont(QFont("Segoe UI", 14))
        field.setMinimumHeight(48)
        field.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        field.setPlaceholderText(placeholder)
        group_layout.addWidget(field)

        layout.addWidget(group)
        return field

    def select_account_type(self, role):
        self.selected_account_type = role
        for button, button_role in ((self.bro_button, "Bro"), (self.buddy_button, "Buddy")):
            button.setProperty("selected", "true" if button_role == role else "false")
            button.style().unpolish(button)
            button.style().polish(button)
            button.update()

    def set_status(self, text, status):
        self.status_label.setText(text)
        self.status_label.setProperty("status", status)
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)
        self.status_label.show()

    def clear_status(self):
        self.status_label.hide()
        self.status_label.setText("")

    def reset_form(self):
        self.email_input.clear()
        self.phone_input.clear()
        self.username_input.clear()
        self.select_account_type("Bro")
        self.clear_status()

    def showEvent(self, event):
        super().showEvent(event)
        self.email_input.setFocus()

    def handle_create_account(self):
        email = self.email_input.text().strip()
        phone = self.phone_input.text().strip()
        username = self.username_input.text().strip()

        if not email or not phone or not username:
            self.set_status("Fill in email, phone number, and user name to continue.", "error")
            return

        self.set_status(
            f"Account draft created for {username} as {self.selected_account_type}.",
            "success",
        )
        self.email_input.clear()
        self.phone_input.clear()
        self.username_input.clear()
