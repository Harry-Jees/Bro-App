import customtkinter as ctk
from design.templates.theme import (
    BORDER_LIGHT,
    FONT_BODY,
    FONT_SUBHEAD,
    ROLE_COLOURS,
    SURFACE_LIGHT,
    TEXT_LIGHT,
    TEXT_MUTED,
)

class BroCard(ctk.CTkFrame):
    def __init__(self, master, title="", subtitle="", body_text="", role="buddy", on_click=None, **kwargs):
        super().__init__(
            master, 
            fg_color=SURFACE_LIGHT, 
            border_color=BORDER_LIGHT, 
            border_width=1, 
            corner_radius=10, 
            **kwargs
        )
        self.role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        self.on_click = on_click
        
        # Left border accent
        self.accent = ctk.CTkFrame(self, width=4, fg_color=self.role_color, corner_radius=0)
        self.accent.pack(side="left", fill="y")
        
        # Content frame
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(side="left", fill="both", expand=True, padx=14, pady=14)
        
        # Title
        if title:
            self.title_label = ctk.CTkLabel(
                self.container, text=title, font=FONT_SUBHEAD, text_color=TEXT_LIGHT, anchor="w"
            )
            self.title_label.pack(fill="x")
            
        # Subtitle
        if subtitle:
            self.subtitle_label = ctk.CTkLabel(
                self.container, text=subtitle, font=("Segoe UI", 13, "bold"), text_color=self.role_color, anchor="w"
            )
            self.subtitle_label.pack(fill="x")
            
        # Body
        if body_text:
            self.body_label = ctk.CTkLabel(
                self.container, text=body_text, font=FONT_BODY, text_color=TEXT_MUTED, anchor="w", justify="left", wraplength=kwargs.get('width', 300) - 40
            )
            self.body_label.pack(fill="x", pady=(5, 0))

        # Click Binding
        if self.on_click:
            self.bind("<Button-1>", lambda e: self.on_click())
            for child in self.winfo_children():
                self._bind_click_recursive(child)

    def _bind_click_recursive(self, widget):
        widget.bind("<Button-1>", lambda e: self.on_click())
        for child in widget.winfo_children():
            self._bind_click_recursive(child)
