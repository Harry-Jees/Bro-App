import customtkinter as ctk
from design.components.sidebar import Sidebar
from design.templates.theme import BG_LIGHT, FONT_BODY, SIDEBAR_BACKGROUND

class BaseWindow(ctk.CTkToplevel):
    def __init__(self, master, user, role):
        """
        Base window for all authenticated views.
        :param master: Root login window
        :param user: Dictionary containing user details
        :param role: 'buddy', 'bro', or 'dude'
        """
        super().__init__(master)
        self.current_user = user
        self.current_role = role
        self.title("BroApp")
        self.geometry("1120x720")
        self.minsize(900, 600)
        self.protocol("WM_DELETE_WINDOW", self.handle_logout)
        
        self.appearance_mode = ctk.get_appearance_mode().lower()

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

    def set_active_nav(self, item):
        if self.sidebar:
            self.sidebar.set_active_item(item)

    def on_navigate(self, item):
        if item == "Logout":
            self.handle_logout()
        else:
            self.set_active_nav(item)
            print(f"Navigating to {item}")

    def switch_frame(self, new_frame_class):
        # Implementation for switching content between different page classes
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        new_frame_class(self.content_frame).pack(fill="both", expand=True)

    def toggle_theme(self, dark_mode=None):
        if dark_mode is None:
            dark_mode = self.appearance_mode == "light"
        self.appearance_mode = "dark" if dark_mode else "light"
        ctk.set_appearance_mode(self.appearance_mode)
        self.content_frame.configure(fg_color=BG_LIGHT)

    def handle_logout(self):
        if self.master:
            self.master.deiconify()
        self.destroy()
