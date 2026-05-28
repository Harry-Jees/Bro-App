import customtkinter as ctk
from design.templates.theme import ROLE_COLOURS, SUCCESS, DANGER

class Toast(ctk.CTkFrame):
    def __init__(self, parent, message, toast_type="info", duration=4000):
        # Color mapping
        colors = {
            "info": ROLE_COLOURS["buddy"],
            "success": SUCCESS,
            "warning": ROLE_COLOURS["dude"],
            "error": DANGER
        }
        color = colors.get(toast_type, colors["info"])
        
        super().__init__(
            parent, 
            fg_color=color, 
            corner_radius=6
        )
        
        self.label = ctk.CTkLabel(
            self, text=message, text_color="white", font=("Segoe UI", 12), padx=20, pady=10
        )
        self.label.pack()
        
        # Position top-right
        self.place(relx=0.95, rely=0.05, anchor="ne")
        
        # Auto-dismiss
        self.after(duration, self.destroy)

def show_toast(parent, message, toast_type="info", duration=4000):
    Toast(parent, message, toast_type, duration)
