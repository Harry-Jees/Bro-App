import customtkinter as ctk
from pathlib import Path
from PIL import Image
from design.templates.theme import FONT_BODY, FONT_HEADING, PRIMARY, ROLE_COLOURS, DANGER, SIDEBAR_BACKGROUND, TEXT_LIGHT, TEXT_MUTED

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, role="buddy", user=None, nav_items=None, on_navigate=None, **kwargs):
        role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        super().__init__(
            master, 
            width=200, 
            corner_radius=0, 
            fg_color=SIDEBAR_BACKGROUND,
            **kwargs
        )
        self.role = role
        self.role_color = role_color
        self.user = user
        self.on_navigate = on_navigate
        self.active_button = None
        
        # Top: Logo & User Info
        logo_path = Path(__file__).resolve().parents[2] / "assets" / "logo.png"
        if logo_path.exists() and logo_path.stat().st_size > 0:
            logo_image = ctk.CTkImage(
                light_image=Image.open(logo_path),
                dark_image=Image.open(logo_path),
                size=(130, 71),
            )
            self.logo_label = ctk.CTkLabel(self, image=logo_image, text="")
            self.logo_label.image = logo_image
        else:
            self.logo_label = ctk.CTkLabel(
                self, text="BroApp", font=FONT_HEADING, text_color=role_color
            )
        self.logo_label.pack(pady=(30, 10))
        
        self.user_label = ctk.CTkLabel(
            self, text=user.get('name', 'User') if user else 'Guest', font=FONT_BODY, text_color=TEXT_LIGHT
        )
        self.user_label.pack(pady=(0, 5))

        self.location_label = ctk.CTkLabel(
            self,
            text=f"Location: {user.get('city', 'Metroville') if user else 'Metroville'}",
            font=("Segoe UI", 11),
            text_color=TEXT_MUTED,
        )
        self.location_label.pack(pady=(0, 8))
        
        self.role_badge = ctk.CTkLabel(
            self, text=role.upper(), font=("Segoe UI", 10, "bold"), 
            fg_color=role_color, text_color="white", corner_radius=10
        )
        self.role_badge.pack(pady=(0, 20), padx=50, fill="x")
        
        # Nav Items
        self.buttons = {}
        if nav_items:
            for item in nav_items:
                btn = ctk.CTkButton(
                    self, 
                    text=item, 
                    height=44, 
                    fg_color="transparent", 
                    text_color=TEXT_LIGHT,
                    hover_color=PRIMARY,
                    anchor="w",
                    corner_radius=0,
                    font=FONT_BODY,
                    command=lambda i=item: self._handle_click(i)
                )
                btn.pack(fill="x")
                self.buttons[item] = btn

        if nav_items:
            self.set_active_item(nav_items[0])

        # Bottom: Logout
        self.logout_btn = ctk.CTkButton(
            self, 
            text="Logout", 
            fg_color="transparent", 
            text_color=DANGER, 
            hover_color="#E5E7EB",
            font=("Segoe UI", 13, "bold"),
            command=lambda: self._handle_click("Logout")
        )
        self.logout_btn.pack(side="bottom", fill="x", pady=20)

        self.appearance_var = ctk.BooleanVar(value=ctk.get_appearance_mode().lower() == "dark")
        self.theme_switch = ctk.CTkSwitch(
            self,
            text="Dark mode",
            variable=self.appearance_var,
            onvalue=True,
            offvalue=False,
            text_color=TEXT_MUTED,
            font=("Segoe UI", 11),
            command=self._toggle_theme,
        )
        self.theme_switch.pack(side="bottom", pady=(0, 10))

    def set_active_item(self, item):
        if item is None:
            return

        if self.active_button:
            self.active_button.configure(fg_color="transparent", text_color=TEXT_LIGHT)

        if item in self.buttons:
            self.active_button = self.buttons[item]
            self.active_button.configure(fg_color=self.role_color, text_color="white")

    def _handle_click(self, item):
        self.set_active_item(item)

        if self.on_navigate:
            self.on_navigate(item)

    def _toggle_theme(self):
        if hasattr(self.master, "toggle_theme"):
            self.master.toggle_theme(self.appearance_var.get())

    def _lighten(self, hex_color, factor):
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        light_rgb = tuple(min(255, int(c + (255 - c) * factor)) for c in rgb)
        return '#{:02x}{:02x}{:02x}'.format(*light_rgb)
