import customtkinter as ctk
import re
from design.components.button import BroButton
from design.components.input_field import BroInput
from design.components.toast import show_toast
from design.templates.theme import *
from database.queries.user_queries import create_user, get_user_by_email_any
from database.db_connection import get_last_error

class SignupScreen(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("BroApp - Create Account")
        self.resizable(False, False)
        self._center_window(500, 520)
        self.protocol("WM_DELETE_WINDOW", self.open_login)
        
        self.frame = ctk.CTkFrame(self, fg_color=BG_LIGHT, corner_radius=15)
        self.frame.pack(pady=20, padx=30, fill="both", expand=True)

        self.label = ctk.CTkLabel(
            self.frame, text="Join BroApp", font=FONT_HEADING, text_color=TEXT_LIGHT
        )
        self.label.pack(pady=(10, 10))

        self.name_input = BroInput(self.frame, placeholder="Full Name")
        self.name_input.pack(pady=5, padx=50, fill="x")

        self.email_input = BroInput(self.frame, placeholder="Email Address")
        self.email_input.pack(pady=5, padx=50, fill="x")

        self.password_input = BroInput(self.frame, placeholder="Password", is_password=True)
        self.password_input.pack(pady=5, padx=50, fill="x")

        self.confirm_password_input = BroInput(self.frame, placeholder="Confirm Password", is_password=True)
        self.confirm_password_input.pack(pady=5, padx=50, fill="x")

        # Role Selector
        self.role_var = ctk.StringVar(value="Buddy")
        self.role_selector = ctk.CTkSegmentedButton(
            self.frame, values=["Buddy", "Bro", "Dude"],
            command=self._update_theme,
            variable=self.role_var,
            font=FONT_SMALL
        )
        self.role_selector.pack(pady=10)

        # City Selector
        self.city_var = ctk.StringVar(value="Metroville")
        self.city_dropdown = ctk.CTkOptionMenu(
            self.frame, values=["Metroville", "Greenwood", "Gateway City"],
            variable=self.city_var, fg_color=ROLE_COLOURS["buddy"],
            button_color=ROLE_COLOURS["buddy"], button_hover_color=ROLE_COLOURS["buddy"]
        )
        self.city_dropdown.pack(pady=5, padx=50, fill="x")

        self.register_btn = BroButton(
            self.frame, text="Register", command=self.handle_register, role="buddy"
        )
        self.register_btn.pack(pady=(20, 10), padx=50, fill="x")

        self.login_link = ctk.CTkLabel(
            self.frame, text="Back to Login", font=FONT_SMALL, text_color=ROLE_COLOURS["buddy"], cursor="hand2"
        )
        self.login_link.pack(pady=5)
        self.login_link.bind("<Button-1>", lambda e: self.open_login())

    def _center_window(self, width, height):
        self.update_idletasks()
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        x = int((screen_w - width) / 2)
        y = int((screen_h - height) / 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

    def _normalize_role(self, role_value):
        return role_value.strip().lower()

    def _update_theme(self, role):
        color = ROLE_COLOURS[self._normalize_role(role)]
        self.role_selector.configure(selected_color=color)
        self.city_dropdown.configure(fg_color=color, button_color=color, button_hover_color=color)
        self.register_btn.configure(fg_color=color, hover_color=self.register_btn._darken(color))
        self.login_link.configure(text_color=color)

    def handle_register(self):
        name = self.name_input.get()
        email = self.email_input.get()
        password = self.password_input.get()
        confirm = self.confirm_password_input.get()
        role = self._normalize_role(self.role_var.get())
        city = self.city_var.get()

        if not all([name, email, password, confirm]):
            show_toast(self, "All fields are required", "error")
            return

        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            show_toast(self, "Invalid email format", "error")
            return
        
        if password != confirm:
            show_toast(self, "Passwords do not match", "error")
            return
        
        if len(password) < 6:
            show_toast(self, "Password min 6 characters", "error")
            return

        if get_user_by_email_any(email):
            show_toast(self, "Email already exists", "error")
            return
        if get_last_error():
            show_toast(self, "Database unavailable. Please try again.", "error")
            return

        user_id = create_user(name, email, password, role, city)
        if not user_id:
            show_toast(self, "Could not create account", "error")
            return

        show_toast(self, "Account created! Please login.", "success")
        self.after(1200, self.open_login)

    def open_login(self, *args):
        if self.master:
            self.master.deiconify()
        self.destroy()
