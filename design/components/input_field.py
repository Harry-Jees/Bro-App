import customtkinter as ctk
from design.templates.theme import ROLE_COLOURS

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
            border_color="#CCCCCC",
            fg_color="#FFFFFF",
            text_color="#2C2C2C",
            placeholder_text_color="#777777",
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
        self.configure(border_color="#CCCCCC")
