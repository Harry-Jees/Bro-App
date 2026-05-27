import customtkinter as ctk
from design.components.button import CustomButton
from design.components.input_field import CustomInput
from design.templates.theme import *

class LoginScreen(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("BroApp - Login")
        self.geometry("400x500")
        self.resizable(False, False)
        
        # Center frame
        self.frame = ctk.CTkFrame(self, fg_color=BG_LIGHT, corner_radius=15)
        self.frame.pack(pady=40, padx=40, fill="both", expand=True)

        # Title
        self.label = ctk.CTkLabel(
            self.frame, text="BroApp Login", font=FONT_HEADING, text_color=TEXT_LIGHT
        )
        self.label.pack(pady=(30, 20))

        # Email
        self.email_input = CustomInput(self.frame, placeholder="Email Address")
        self.email_input.pack(pady=10, padx=30, fill="x")

        # Password
        self.password_input = CustomInput(self.frame, placeholder="Password", is_password=True)
        self.password_input.pack(pady=10, padx=30, fill="x")

        # Role Selection
        self.role_var = ctk.StringVar(value="buddy")
        self.role_frame = ctk.CTkFrame(self.frame, fg_color="transparent")
        self.role_frame.pack(pady=10)
        
        roles = [("Buddy", "buddy"), ("Bro", "bro"), ("Dude", "dude")]
        for text, value in roles:
            rb = ctk.CTkRadioButton(
                self.role_frame, text=text, variable=self.role_var, value=value,
                font=FONT_BODY, text_color=TEXT_LIGHT, border_color=BORDER_LIGHT,
                hover_color=ROLE_COLOURS[value], fg_color=ROLE_COLOURS[value]
            )
            rb.pack(side="left", padx=10)

        # Login button
        self.login_btn = CustomButton(
            self.frame, text="Login", command=self.handle_login, role="buddy" # default color
        )
        self.login_btn.pack(pady=(20, 10), padx=30, fill="x")
        
        # Update button color based on radio selection
        self.role_var.trace_add("write", self._update_theme)

        # Sign up link
        self.signup_label = ctk.CTkLabel(
            self.frame, text="Don't have an account? Sign up", 
            font=FONT_SMALL, text_color=MUTED_LIGHT, cursor="hand2"
        )
        self.signup_label.pack(pady=10)
        self.signup_label.bind("<Button-1>", lambda e: self.open_signup())

    def _update_theme(self, *args):
        role = self.role_var.get()
        self.login_btn.configure(fg_color=ROLE_COLOURS[role])

    def handle_login(self):
        # TODO: Implement DB authentication with bcrypt
        print(f"Logging in as {self.role_var.get()}...")
        # For now, just a placeholder success
        pass

    def open_signup(self):
        from create_acc import SignupScreen
        self.destroy()
        SignupScreen().mainloop()
