import customtkinter as ctk
from design.templates.theme import ROLE_COLOURS, DANGER, SURFACE_LIGHT, TEXT_LIGHT

class BroButton(ctk.CTkButton):
    def __init__(self, master, text, role="buddy", button_type="primary", command=None, **kwargs):
        """
        Custom styled button for BroApp.
        :param role: 'buddy', 'bro', or 'dude'
        :param button_type: 'primary', 'secondary', 'danger', 'disabled'
        """
        role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        
        # Default settings
        fg_color = role_color
        hover_color = self._darken(role_color)
        text_color = "#FFFFFF"
        border_width = 0
        border_color = role_color

        if button_type == "secondary":
            fg_color = SURFACE_LIGHT
            border_color = role_color
            border_width = 1
            text_color = role_color
            hover_color = SURFACE_LIGHT
        elif button_type == "danger":
            fg_color = DANGER
            hover_color = self._darken(DANGER)
            text_color = "#FFFFFF"
            border_color = DANGER
        elif button_type == "disabled":
            fg_color = "#AAAAAA"
            hover_color = "#AAAAAA"
            text_color = "#FFFFFF"
            border_color = "#AAAAAA"
            kwargs['state'] = 'disabled'

        super().__init__(
            master,
            text=text,
            command=command,
            fg_color=fg_color,
            hover_color=hover_color,
            text_color=text_color,
            border_width=border_width,
            border_color=border_color,
            corner_radius=8,
            font=("Segoe UI", 13, "bold"),
            height=40,
            **kwargs
        )

    def _darken(self, hex_color):
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        dark_rgb = tuple(max(0, int(c * 0.85)) for c in rgb)
        return '#{:02x}{:02x}{:02x}'.format(*dark_rgb)
