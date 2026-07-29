import customtkinter as ctk
from design.templates.theme import BORDER_LIGHT, INPUT_BACKGROUND, ROLE_COLOURS, TEXT_LIGHT, TEXT_MUTED

class BroInput(ctk.CTkEntry):
    def __init__(self, master, placeholder="", role="buddy", is_password=False, **kwargs):
        """
        Custom styled input field for BroApp.
        """
        role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        
        super().__init__(
            master,
            placeholder_text=placeholder,
            show="*" if is_password else "",
            height=36,
            corner_radius=6,
            border_width=1,
            border_color=BORDER_LIGHT,
            fg_color=INPUT_BACKGROUND,
            text_color=TEXT_LIGHT,
            placeholder_text_color=TEXT_MUTED,
            font=("Segoe UI", 13),
            **kwargs
        )
        
        # Bind focus events to change border color
        self.role_color = role_color
        self.bind("<FocusIn>", self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)

    def _on_focus_in(self, event):
        self.configure(border_color=self.role_color)

    def _on_focus_out(self, event):
        self.configure(border_color=BORDER_LIGHT)
