import customtkinter as ctk

from design.components.card import BroCard


class HistoryBase(ctk.CTkFrame):
    """Reusable history page scaffold for Buddy and Bro modules."""

    def __init__(self, master, role, title="Task History"):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        self.role = role

        ctk.CTkLabel(
            self,
            text=title,
            font=("Segoe UI", 22, "bold"),
        ).pack(pady=(20, 10), padx=30, anchor="w")

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=20, pady=10)

    def clear_items(self):
        for widget in self.scroll.winfo_children():
            widget.destroy()

    def show_empty(self, message="No history found."):
        ctk.CTkLabel(
            self.scroll,
            text=message,
            font=("Segoe UI", 13, "italic"),
        ).pack(pady=20)

    def add_history_card(self, title, subtitle, body_text, on_click=None):
        card = BroCard(
            self.scroll,
            title=title,
            subtitle=subtitle,
            body_text=body_text,
            role=self.role,
            on_click=on_click,
        )
        card.pack(fill="x", pady=5, padx=10)
        return card
