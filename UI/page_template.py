from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QSizePolicy, QVBoxLayout, QWidget

from UI.components import BlobPage, build_corner_logo, title_font


class PageTemplate(BlobPage):
    def __init__(
        self,
        page_title="New Page",
        page_subtitle="Add your content here.",
        theme="default",
        show_logo=True,
        parent=None,
    ):
        super().__init__(theme, parent)
        self.page_title = page_title
        self.page_subtitle = page_subtitle
        self.show_logo = show_logo

        self.outer_layout = None
        self.card_layout = None
        self.body_layout = None

        self.init_ui()

    def init_ui(self):
        self.outer_layout = QVBoxLayout()
        self.outer_layout.setContentsMargins(32, 24, 32, 28)
        self.outer_layout.setSpacing(12)

        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        if self.show_logo:
            top_row.addWidget(
                build_corner_logo(),
                alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop,
            )
        top_row.addStretch()
        self.outer_layout.addLayout(top_row)

        card = QWidget()
        card.setObjectName("glassCard")
        card.setMaximumWidth(1360)
        card.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)

        self.card_layout = QVBoxLayout()
        self.card_layout.setContentsMargins(46, 40, 46, 40)
        self.card_layout.setSpacing(14)

        title = QLabel(self.page_title)
        title.setFont(title_font(30))
        title.setStyleSheet("color: #0F172A;")
        self.card_layout.addWidget(title)

        subtitle = QLabel(self.page_subtitle)
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setProperty("muted", True)
        subtitle.setWordWrap(True)
        self.card_layout.addWidget(subtitle)

        self.body_layout = QVBoxLayout()
        self.body_layout.setContentsMargins(0, 10, 0, 0)
        self.body_layout.setSpacing(16)
        self.card_layout.addLayout(self.body_layout)

        card.setLayout(self.card_layout)
        self.outer_layout.addWidget(card, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        self.outer_layout.addStretch()
        self.setLayout(self.outer_layout)

    def add_section_widget(self, widget):
        self.body_layout.addWidget(widget)

    def add_section_title(self, text):
        label = QLabel(text)
        label.setFont(QFont("Segoe UI", 14, QFont.Weight.DemiBold))
        label.setStyleSheet("color: #0F172A;")
        self.body_layout.addWidget(label)
        return label

    def add_muted_text(self, text):
        label = QLabel(text)
        label.setFont(QFont("Segoe UI", 11))
        label.setProperty("muted", True)
        label.setWordWrap(True)
        self.body_layout.addWidget(label)
        return label

    def add_canvas_area(self, title="Canvas Area", min_height=320):
        panel = QWidget()
        panel.setObjectName("softPanel")
        panel.setMinimumHeight(min_height)

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(28, 24, 28, 24)
        panel_layout.setSpacing(10)

        panel_title = QLabel(title)
        panel_title.setFont(QFont("Segoe UI", 14, QFont.Weight.DemiBold))
        panel_title.setStyleSheet("color: #0F172A;")
        panel_layout.addWidget(panel_title)

        panel_text = QLabel("Use this large white area to place cards, tables, forms, charts, or other widgets later.")
        panel_text.setFont(QFont("Segoe UI", 11))
        panel_text.setProperty("muted", True)
        panel_text.setWordWrap(True)
        panel_layout.addWidget(panel_text)
        panel_layout.addStretch()

        self.body_layout.addWidget(panel)
        return panel
