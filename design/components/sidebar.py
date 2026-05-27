import customtkinter as ctk
from design.templates.theme import ROLE_COLOURS

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, role="buddy", user=None, **kwargs):
        role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        bg_tint = self._lighten(role_color, 0.9) # Light tint for sidebar background
        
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
        
        # User Info Section
        self.user_label = ctk.CTkLabel(
            self, 
            text=f"Welcome, {user.get('name', 'User') if user else 'Guest'}", 
            font=("Segoe UI", 14, "bold"),
            text_color="#2C2C2C"
        )
        self.user_label.pack(pady=20, padx=10)
        
        # Navigation Items (Placeholders - will be populated based on role)
        self.nav_buttons = []
        self._add_nav_items()

    def _add_nav_items(self):
        if self.role == "buddy":
            items = ["Home", "Post Task", "My Tasks", "Find Bro", "Chat", "Request Driver", "History", "Logout"]
        elif self.role == "bro":
            items = ["Home", "Task List", "My Tasks", "History", "Chat", "Logout"]
        else: # dude
            items = ["Dashboard", "All Tasks", "All Users", "Driver Requests", "Reviews", "Logout"]
            
        for item in items:
            btn = ctk.CTkButton(
                self, 
                text=item, 
                height=44, 
                fg_color="transparent", 
                text_color="#2C2C2C",
                hover_color=self.role_color,
                anchor="w",
                corner_radius=0,
                font=("Segoe UI", 13)
            )
            btn.pack(fill="x")
            self.nav_buttons.append(btn)

    def _lighten(self, hex_color, factor):
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        light_rgb = tuple(min(255, int(c + (255 - c) * factor)) for c in rgb)
        return '#{:02x}{:02x}{:02x}'.format(*light_rgb)
