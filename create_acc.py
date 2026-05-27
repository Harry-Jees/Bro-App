import customtkinter as ctk
from design.components.button import CustomButton
from design.components.input_field import CustomInput
from design.templates.theme import *

class SignupScreen(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("BroApp - Create Account")
        self.geometry("400x600")
        self.resizable(False, False)
        
        # Center frame
        self.frame = ctk.CTkFrame(self, fg_color=BG_LIGHT, corner_radius=15)
        self.frame.pack(pady=40, padx=40, fill="both", expand=True)

        # Title
        self.label = ctk.CTkLabel(
            self.frame, text="Join BroApp", font=FONT_HEADING, text_color=TEXT_LIGHT
        )
        self.label.pack(pady=(20, 10))

        # Full Name
        self.name_input = CustomInput(self.frame, placeholder="Full Name")
        self.name_input.pack(pady=5, padx=30, fill="x")

        # Email
        self.email_input = CustomInput(self.frame, placeholder="Email Address")
        self.email_input.pack(pady=5, padx=30, fill="x")

        # Password
        self.password_input = CustomInput(self.frame, placeholder="Create Password", is_password=True)
        self.password_input.pack(pady=5, padx=30, fill="x")

        # City Selection
        self.city_label = ctk.CTkLabel(self.frame, text="Select City", font=FONT_SMALL, text_color=MUTED_LIGHT)
        self.city_label.pack(pady=(10, 0), padx=30, anchor="w")
        
        self.city_var = ctk.StringVar(value="city_a")
        self.city_dropdown = ctk.CTkOptionMenu(
            self.frame, values=["city_a", "city_b", "city_c"],
            variable=self.city_var, fg_color=ROLE_COLOURS["buddy"],
            button_color=ROLE_COLOURS["buddy"], button_hover_color=ROLE_COLOURS["buddy"]
        )
        self.city_dropdown.pack(pady=5, padx=30, fill="x")

        # Role Selection
        self.role_label = ctk.CTkLabel(self.frame, text="I am a...", font=FONT_SMALL, text_color=MUTED_LIGHT)
        self.role_label.pack(pady=(10, 0), padx=30, anchor="w")
        
        self.role_var = ctk.StringVar(value="buddy")
        self.role_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        self.role_frame.pack(pady=5)
        
        roles = [("Buddy", "buddy"), ("Bro", "bro"), ("Dude", "dude")]
        for text, value in roles:
            rb = ctk.CTkRadioButton(
                self.role_frame, text=text, variable=self.role_var, value=value,
                font=FONT_SMALL, text_color=TEXT_LIGHT,
                fg_color=ROLE_COLOURS[value]
            )
            rb.pack(side="left", padx=5)

        # Signup button
        self.signup_btn = CustomButton(
            self.frame, text="Create Account", command=self.handle_signup
        )
        self.signup_btn.pack(pady=(20, 10), padx=30, fill="x")
        
        self.role_var.trace_add("write", self._update_theme)

        # Back to Login
        self.login_label = ctk.CTkLabel(
            self.frame, text="Already have an account? Login", 
            font=FONT_SMALL, text_color=MUTED_LIGHT, cursor="hand2"
        )
        self.login_label.pack(pady=10)
        self.login_label.bind("<Button-1>", lambda e: self.open_login())

    def _update_theme(self, *args):
        role = self.role_var.get()
        color = ROLE_COLOURS[role]
        self.signup_btn.configure(fg_color=color)
        self.city_dropdown.configure(fg_color=color, button_color=color, button_hover_color=color)

    def handle_signup(self):
        # TODO: Implement DB insertion with bcrypt
        print(f"Signing up as {self.role_var.get()}...")
        pass

    def open_login(self):
        from openup_loginpage import LoginScreen
        self.destroy()
        LoginScreen().mainloop()
