import customtkinter as ctk
from design.templates.theme import ROLE_COLOURS, DANGER

class CustomButton(ctk.CTkButton):
    def __init__(self, master, text, command=None, role="buddy", style="primary", **kwargs):
        """
        Custom styled button for BroApp.
        :param role: 'buddy', 'bro', or 'dude'
        :param style: 'primary', 'secondary', 'danger'
        """
        self.role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        
        if style == "primary":
            fg_color = self.role_color
            hover_color = self._darken(self.role_color)
            text_color = "#FFFFFF"
            border_width = 0
        elif style == "secondary":
            fg_color = "transparent"
            hover_color = "#F0F0F0"
            text_color = self.role_color
            border_width = 1
            kwargs['border_color'] = self.role_color
        elif style == "danger":
            fg_color = DANGER
            hover_color = "#B71C1C"
            text_color = "#FFFFFF"
            border_width = 0
        else:
            fg_color = "#AAAAAA"
            hover_color = "#888888"
            text_color = "#FFFFFF"
            border_width = 0

        super().__init__(
            master, 
            text=text, 
            command=command, 
            fg_color=fg_color,
            hover_color=hover_color,
            text_color=text_color,
            border_width=border_width,
            corner_radius=8,
            font=("Segoe UI", 13),
            **kwargs
        )

    def _darken(self, hex_color):
        # Simple darken logic for hover effect
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        dark_rgb = tuple(max(0, int(c * 0.85)) for c in rgb)
        return '#{:02x}{:02x}{:02x}'.format(*dark_rgb)
