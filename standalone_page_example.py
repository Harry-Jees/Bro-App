from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QLabel, QWidget, QVBoxLayout

from UI.page_template import PageTemplate


class StandalonePageExample(PageTemplate):
    def __init__(self, parent=None):
        super().__init__(
            page_title="Standalone Example",
            page_subtitle="This example lives outside all folders but still uses the same shared UI template.",
            theme="default",
            show_logo=True,
            parent=parent,
        )

        self.build_content()

    def build_content(self):
        self.add_section_title("Why This File Exists")
        self.add_muted_text(
            "This standalone example is meant to show a bigger, more usable white center area for future widgets."
        )
        self.add_canvas_area("Standalone Widget Area", min_height=380)
