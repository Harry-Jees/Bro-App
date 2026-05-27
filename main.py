# main.py
import customtkinter as ctk
from openup_loginpage import LoginScreen

def main():
    # Set global appearance
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue") # Base theme, overridden by role colors
    
    app = LoginScreen()
    app.mainloop()

if __name__ == "__main__":
    main()
