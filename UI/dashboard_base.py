from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from UI.components import BlobPage, RippleButton, build_corner_logo, title_font


class DashboardPage(BlobPage):
    def __init__(self, role_name, on_logout, parent=None):
        super().__init__("dashboard", parent)
        self.role_name = role_name
        self.on_logout = on_logout
        self.init_ui()

    def init_ui(self):
        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(32, 24, 32, 28)
        outer_layout.setSpacing(14)

        top_row = QHBoxLayout()
        top_row.addWidget(build_corner_logo(), alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        top_row.addSpacing(12)
        role_badge = QLabel(f"{self.role_name} Space")
        role_badge.setProperty("eyebrow", True)
        top_row.addWidget(role_badge, alignment=Qt.AlignmentFlag.AlignLeft)
        top_row.addStretch()

        logout_button = RippleButton("Back to Login", ripple_color="#60A5FA")
        logout_button.setProperty("variant", "secondary")
        logout_button.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_button.setMinimumHeight(44)
        logout_button.clicked.connect(self.on_logout)
        top_row.addWidget(logout_button)
        outer_layout.addLayout(top_row)

        card = QWidget()
        card.setObjectName("glassCard")
        card.setMaximumWidth(1360)
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(46, 40, 46, 40)
        card_layout.setSpacing(18)

        title = QLabel(f"Hello {self.role_name}")
        title.setFont(title_font(36))
        title.setAlignment(Qt.AlignmentFlag.AlignLeft)
        title.setStyleSheet("color: #0F172A;")
        card_layout.addWidget(title)

        subtitle = QLabel(f"This is the {self.role_name.lower()} dashboard.")
        subtitle.setFont(QFont("Segoe UI", 14, QFont.Weight.Medium))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignLeft)
        subtitle.setProperty("muted", True)
        card_layout.addWidget(subtitle)

        hint = QLabel("The main routing is ready, so this screen now gives you a cleaner starting point for the next dashboard build.")
        hint.setFont(QFont("Segoe UI", 12))
        hint.setAlignment(Qt.AlignmentFlag.AlignLeft)
        hint.setProperty("muted", True)
        hint.setWordWrap(True)
        card_layout.addWidget(hint)

        grid = QGridLayout()
        grid.setHorizontalSpacing(18)
        grid.setVerticalSpacing(18)

        summary_panel = QWidget()
        summary_panel.setObjectName("softPanel")
        summary_panel.setMinimumHeight(160)
        summary_layout = QVBoxLayout(summary_panel)
        summary_layout.setContentsMargins(24, 22, 24, 22)
        summary_layout.setSpacing(8)

        summary_title = QLabel("Overview")
        summary_title.setFont(QFont("Segoe UI", 14, QFont.Weight.DemiBold))
        summary_title.setStyleSheet("color: #0F172A;")
        summary_layout.addWidget(summary_title)

        summary_text = QLabel(f"You are signed in as {self.role_name.lower()}. This top section can hold quick stats, shortcuts, or status widgets.")
        summary_text.setFont(QFont("Segoe UI", 11))
        summary_text.setProperty("muted", True)
        summary_text.setWordWrap(True)
        summary_layout.addWidget(summary_text)
        summary_layout.addStretch()

        quick_panel = QWidget()
        quick_panel.setObjectName("softPanel")
        quick_panel.setMinimumHeight(160)
        quick_layout = QVBoxLayout(quick_panel)
        quick_layout.setContentsMargins(24, 22, 24, 22)
        quick_layout.setSpacing(8)

        quick_title = QLabel("Quick Actions")
        quick_title.setFont(QFont("Segoe UI", 14, QFont.Weight.DemiBold))
        quick_title.setStyleSheet("color: #0F172A;")
        quick_layout.addWidget(quick_title)

        quick_text = QLabel("Keep this block for actions or notifications while leaving the large area below open for upcoming dashboard widgets.")
        quick_text.setFont(QFont("Segoe UI", 11))
        quick_text.setProperty("muted", True)
        quick_text.setWordWrap(True)
        quick_layout.addWidget(quick_text)
        quick_layout.addStretch()

        focus_panel = QWidget()
        focus_panel.setObjectName("softPanel")
        focus_panel.setMinimumHeight(320)
        focus_layout = QVBoxLayout(focus_panel)
        focus_layout.setContentsMargins(28, 24, 28, 24)
        focus_layout.setSpacing(10)

        focus_title = QLabel("Main Widget Area")
        focus_title.setFont(QFont("Segoe UI", 15, QFont.Weight.DemiBold))
        focus_title.setStyleSheet("color: #0F172A;")
        focus_layout.addWidget(focus_title)

        focus_text = QLabel("This larger white section is intentionally left open so you can add tables, cards, charts, forms, or any role-specific content later.")
        focus_text.setFont(QFont("Segoe UI", 11))
        focus_text.setProperty("muted", True)
        focus_text.setWordWrap(True)
        focus_layout.addWidget(focus_text)
        focus_layout.addStretch()

        grid.addWidget(summary_panel, 0, 0)
        grid.addWidget(quick_panel, 0, 1)
        grid.addWidget(focus_panel, 1, 0, 1, 2)
        card_layout.addLayout(grid)

        card.setLayout(card_layout)
        outer_layout.addWidget(card, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        outer_layout.addStretch()
        self.setLayout(outer_layout)
