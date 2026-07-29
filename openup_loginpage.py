import customtkinter as ctk
from pathlib import Path
from PIL import Image
from design.components.button import BroButton
from design.components.input_field import BroInput
from design.components.toast import show_toast
from design.templates.theme import *
from database.queries.user_queries import get_user_by_email_any
from database.db_connection import get_last_error
import bcrypt

class LoginScreen(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("BroApp - Login")
        self.resizable(False, False)
        self._center_window(500, 520)
        
        # UI Layout
        self.frame = ctk.CTkFrame(self, fg_color=BG_LIGHT, corner_radius=15)
        self.frame.pack(pady=30, padx=30, fill="both", expand=True)

        logo_path = Path(__file__).resolve().parent / "assets" / "logo.png"
        if logo_path.exists() and logo_path.stat().st_size > 0:
            logo_image = ctk.CTkImage(
                light_image=Image.open(logo_path),
                dark_image=Image.open(logo_path),
                size=(160, 87),
            )
            self.label = ctk.CTkLabel(self.frame, image=logo_image, text="")
            self.label.image = logo_image
        else:
            self.label = ctk.CTkLabel(
                self.frame, text="BroApp", font=("Segoe UI", 32, "bold"), text_color=TEXT_LIGHT
            )
        self.label.pack(pady=(20, 10))

        self.email_input = BroInput(self.frame, placeholder="Email Address")
        self.email_input.pack(pady=10, padx=50, fill="x")

        self.password_input = BroInput(self.frame, placeholder="Password", is_password=True)
        self.password_input.pack(pady=10, padx=50, fill="x")

        self.login_btn = BroButton(
            self.frame, text="Login", command=self.handle_login, role="buddy"
        )
        self.login_btn.pack(pady=(20, 10), padx=50, fill="x")

        self.signup_link = ctk.CTkLabel(
            self.frame, text="Create Account", font=FONT_SMALL, text_color=ROLE_COLOURS["buddy"], cursor="hand2"
        )
        self.signup_link.pack(pady=5)
        self.signup_link.bind("<Button-1>", lambda e: self.open_signup())

    def _center_window(self, width, height):
        self.update_idletasks()
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        x = int((screen_w - width) / 2)
        y = int((screen_h - height) / 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

    def handle_login(self):
        email = self.email_input.get()
        password = self.password_input.get()

        if not email or not password:
            show_toast(self, "Please fill all fields", "error")
            return

        # Fetch user
        user = get_user_by_email_any(email)
        if get_last_error():
            show_toast(self, "Database unavailable. Please try again.", "error")
            return
        if user and bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
            show_toast(self, "Login successful!", "success")
            self.open_home(user, user['role'])
        else:
            show_toast(self, "Invalid email or password", "error")

    def open_home(self, user, role):
        try:
            self.withdraw()
            if role == "buddy":
                from Buddy.buddy_home import BuddyHome
                BuddyHome(self, user, role)
            elif role == "bro":
                from Bro.bro_home import BroHome
                BroHome(self, user, role)
            else:
                from Dude.dude_dashboard import DudeDashboard
                DudeDashboard(self, user, role)
        except Exception as exc:
            self.deiconify()
            show_toast(self, f"Could not open dashboard: {exc}", "error")

    def open_signup(self):
        try:
            from create_acc import SignupScreen
            self.withdraw()
            SignupScreen(self)
        except Exception as exc:
            self.deiconify()
            show_toast(self, f"Could not open signup: {exc}", "error")
