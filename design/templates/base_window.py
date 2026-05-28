import customtkinter as ctk
from design.components.sidebar import Sidebar
from design.templates.theme import BG_LIGHT, BG_DARK

class BaseWindow(ctk.CTk):
    def __init__(self, user, role):
        """
        Base window for all authenticated views.
        :param user: Dictionary containing user details
        :param role: 'buddy', 'bro', or 'dude'
        """
        super().__init__()
        self.current_user = user
        self.current_role = role
        self.title("BroApp")
        self.geometry("1000x650")
        
        self.appearance_mode = "light"
        ctk.set_appearance_mode(self.appearance_mode)

        # Sidebar (will be populated with correct nav items in subclasses)
        self.sidebar = None 
        self.content_frame = ctk.CTkFrame(self, fg_color=BG_LIGHT, corner_radius=0)
        self.content_frame.pack(side="right", fill="both", expand=True)

    def setup_sidebar(self, nav_items):
        if self.sidebar:
            self.sidebar.destroy()
        self.sidebar = Sidebar(
            self, 
            role=self.current_role, 
            user=self.current_user, 
            nav_items=nav_items,
            on_navigate=self.on_navigate
        )
        self.sidebar.pack(side="left", fill="y")

    def on_navigate(self, item):
        if item == "Logout":
            self.handle_logout()
        else:
            print(f"Navigating to {item}")

    def switch_frame(self, new_frame_class):
        # Implementation for switching content between different page classes
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        new_frame_class(self.content_frame).pack(fill="both", expand=True)

    def toggle_theme(self):
        if self.appearance_mode == "light":
            self.appearance_mode = "dark"
            self.content_frame.configure(fg_color=BG_DARK)
        else:
            self.appearance_mode = "light"
            self.content_frame.configure(fg_color=BG_LIGHT)
        ctk.set_appearance_mode(self.appearance_mode)

    def handle_logout(self):
        from openup_loginpage import LoginScreen
        self.destroy()
        LoginScreen().mainloop()
