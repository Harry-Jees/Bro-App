import customtkinter as ctk
from design.components.button import BroButton
from design.components.input_field import BroInput
from design.components.toast import show_toast
from design.templates.theme import *
from database.queries.user_queries import get_user_by_email
import bcrypt

class LoginScreen(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("BroApp - Login")
        self.resizable(False, False)
        self._center_window(500, 400)
        
        # UI Layout
        self.frame = ctk.CTkFrame(self, fg_color=BG_LIGHT, corner_radius=15)
        self.frame.pack(pady=30, padx=30, fill="both", expand=True)

        self.label = ctk.CTkLabel(
            self.frame, text="BroApp", font=("Segoe UI", 32, "bold"), text_color=TEXT_LIGHT
        )
        self.label.pack(pady=(20, 10))

        self.email_input = BroInput(self.frame, placeholder="Email Address")
        self.email_input.pack(pady=10, padx=50, fill="x")

        self.password_input = BroInput(self.frame, placeholder="Password", is_password=True)
        self.password_input.pack(pady=10, padx=50, fill="x")

        # Role Selector
        self.role_var = ctk.StringVar(value="Buddy")
        self.role_selector = ctk.CTkSegmentedButton(
            self.frame, values=["Buddy", "Bro", "Dude"],
            command=self._update_theme,
            variable=self.role_var,
            font=FONT_BODY,
            selected_color=ROLE_COLOURS["buddy"],
        )
        self.role_selector.pack(pady=10)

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

    def _normalize_role(self, role_value):
        return role_value.strip().lower()

    def _update_theme(self, role):
        normalized = self._normalize_role(role)
        color = ROLE_COLOURS[normalized]
        self.role_selector.configure(selected_color=color)
        self.login_btn.configure(fg_color=color, hover_color=self.login_btn._darken(color))
        self.signup_link.configure(text_color=color)

    def handle_login(self):
        email = self.email_input.get()
        password = self.password_input.get()
        role = self._normalize_role(self.role_var.get())

        if not email or not password:
            show_toast(self, "Please fill all fields", "error")
            return

        # Fetch user
        user = get_user_by_email(email, role)
        if user and bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
            show_toast(self, "Login successful!", "success")
            self.open_home(user, role)
        else:
            show_toast(self, "Invalid email or password", "error")

    def open_home(self, user, role):
        if role == "buddy":
            from buddy.buddy_home import BuddyHome
            self.destroy()
            BuddyHome(user, role).mainloop()
        elif role == "bro":
            from bro.bro_home import BroHome
            self.destroy()
            BroHome(user, role).mainloop()
        else:
            from dude.dude_dashboard import DudeDashboard
            self.destroy()
            DudeDashboard(user, role).mainloop()

    def open_signup(self):
        from create_acc import SignupScreen
        self.destroy()
        SignupScreen().mainloop()
