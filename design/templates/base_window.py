import customtkinter as ctk
from design.components.sidebar import Sidebar
from design.templates.theme import BG_LIGHT

class BaseWindow(ctk.CTk):
    def __init__(self, user, role):
        """
        Base window for all authenticated views.
        :param user: Dictionary containing user details
        :param role: 'buddy', 'bro', or 'dude'
        """
        super().__init__()
        self.user = user
        self.role = role
        self.title(f"BroApp - {role.capitalize()}")
        self.geometry("1000x650")
        ctk.set_appearance_mode("light")

        # Sidebar
        self.sidebar = Sidebar(self, role=role, user=user)
        self.sidebar.pack(side="left", fill="y")

        # Main Content Area
        self.content = ctk.CTkFrame(self, fg_color=BG_LIGHT, corner_radius=0)
        self.content.pack(side="right", fill="both", expand=True)
        
        # Header / Title in content area
        self.page_title = ctk.CTkLabel(
            self.content, 
            text="Dashboard", 
            font=("Segoe UI", 22, "bold"),
            text_color="#2C2C2C"
        )
        self.page_title.pack(pady=(20, 10), padx=30, anchor="w")
        
        # Simple accent underline as per design doc
        self.accent = ctk.CTkFrame(
            self.content, 
            height=3, 
            width=100, 
            fg_color=self.sidebar.role_color
        )
        self.accent.pack(pady=(0, 20), padx=30, anchor="w")
