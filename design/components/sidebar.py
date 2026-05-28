import customtkinter as ctk
from design.templates.theme import ROLE_COLOURS, DANGER

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, role="buddy", user=None, nav_items=None, on_navigate=None, **kwargs):
        role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        bg_tint = self._lighten(role_color, 0.9)
        
        super().__init__(
            master, 
            width=200, 
            corner_radius=0, 
            fg_color=bg_tint, 
            **kwargs
        )
        self.role = role
        self.role_color = role_color
        self.user = user
        self.on_navigate = on_navigate
        self.active_button = None
        
        # Top: Logo & User Info
        self.logo_label = ctk.CTkLabel(
            self, text="BroApp", font=("Segoe UI", 24, "bold"), text_color=role_color
        )
        self.logo_label.pack(pady=(30, 10))
        
        self.user_label = ctk.CTkLabel(
            self, text=user.get('name', 'User') if user else 'Guest', font=("Segoe UI", 14, "bold"), text_color="#2C2C2C"
        )
        self.user_label.pack(pady=(0, 5))
        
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
                    text_color="#2C2C2C",
                    hover_color=role_color,
                    anchor="w",
                    corner_radius=0,
                    font=("Segoe UI", 13),
                    command=lambda i=item: self._handle_click(i)
                )
                btn.pack(fill="x")
                self.buttons[item] = btn

        # Bottom: Logout
        self.logout_btn = ctk.CTkButton(
            self, 
            text="Logout", 
            fg_color="transparent", 
            text_color=DANGER, 
            hover_color="#FFEBEE",
            font=("Segoe UI", 13, "bold"),
            command=lambda: self._handle_click("Logout")
        )
        self.logout_btn.pack(side="bottom", fill="x", pady=20)

    def _handle_click(self, item):
        # Update active state UI
        if self.active_button:
            self.active_button.configure(fg_color="transparent", text_color="#2C2C2C")
        
        if item in self.buttons:
            self.active_button = self.buttons[item]
            self.active_button.configure(fg_color=self.role_color, text_color="white")
            
        if self.on_navigate:
            self.on_navigate(item)

    def _lighten(self, hex_color, factor):
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        light_rgb = tuple(min(255, int(c + (255 - c) * factor)) for c in rgb)
        return '#{:02x}{:02x}{:02x}'.format(*light_rgb)
