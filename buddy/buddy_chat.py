import customtkinter as ctk
from design.templates.theme import INPUT_BACKGROUND, ROLE_COLOURS, SURFACE_DARK, SURFACE_LIGHT, TEXT_LIGHT

class BuddyChatView(ctk.CTkFrame):
    def __init__(self, master, task_id=None):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        self.task_id = task_id
        
        ctk.CTkLabel(self, text="Chat", font=("Segoe UI", 22, "bold")).pack(pady=(20, 10), padx=30, anchor="w")
        
        # Split view
        self.paned = ctk.CTkFrame(self, fg_color=SURFACE_LIGHT, corner_radius=10)
        self.paned.pack(fill="both", expand=True, padx=30, pady=10)
        
        # Left: Conversations / Friends
        self.left_panel = ctk.CTkFrame(self.paned, width=200, fg_color=SURFACE_DARK, corner_radius=0)
        self.left_panel.pack(side="left", fill="y")
        ctk.CTkLabel(self.left_panel, text="Conversations", font=("Segoe UI", 13, "bold")).pack(pady=10)
        
        # Right: Messages
        self.right_panel = ctk.CTkFrame(self.paned, fg_color=SURFACE_LIGHT, corner_radius=0)
        self.right_panel.pack(side="left", fill="both", expand=True)
        
        self.msg_display = ctk.CTkTextbox(self.right_panel, state="disabled")
        self.msg_display.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.input_area = ctk.CTkFrame(self.right_panel, fg_color="transparent")
        self.input_area.pack(fill="x", padx=10, pady=(0, 10))
        
        from design.templates.theme import ROLE_COLOURS

        self.entry = ctk.CTkEntry(self.input_area, fg_color=INPUT_BACKGROUND, text_color=TEXT_LIGHT, font=("Segoe UI", 13))
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.send_btn = ctk.CTkButton(self.input_area, text="Send", width=60, fg_color=ROLE_COLOURS["buddy"])
        self.send_btn.pack(side="left")
