import customtkinter as ctk
from design.components.card import BroCard
from database.queries.review_queries import get_reviews_for_bro
from database.queries.user_queries import get_all_users_by_role, get_user_by_id
from database.db_connection import execute_query

class ReviewsPanelView(ctk.CTkFrame):
    """Admin read-only view of all platform reviews."""
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master

        ctk.CTkLabel(
            self, text="Platform Reviews", font=("Segoe UI", 22, "bold")
        ).pack(pady=(20, 10), padx=30, anchor="w")

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=20, pady=10)

        self._refresh()

    def _refresh(self):
        for w in self.scroll.winfo_children():
            w.destroy()

        reviews = execute_query(
            "SELECT * FROM reviews ORDER BY created_at DESC"
        )
        if not reviews:
            ctk.CTkLabel(
                self.scroll, text="No reviews yet.",
                font=("Segoe UI", 13, "italic"),
            ).pack(pady=20)
            return

        for r in reviews:
            buddy = get_user_by_id(r["buddy_id"])
            bro = get_user_by_id(r["bro_id"])
            buddy_name = buddy["name"] if buddy else "Unknown"
            bro_name = bro["name"] if bro else "Unknown"
            stars = "⭐" * r["rating"]
            BroCard(
                self.scroll,
                title=f"{stars}  ({r['rating']}/5)",
                subtitle=f"Buddy: {buddy_name} → Bro: {bro_name}",
                body_text=(
                    f"{r.get('comment', '')}\n"
                    f"Date: {r['created_at'].strftime('%Y-%m-%d')}"
                ),
                role="dude",
            ).pack(fill="x", pady=5, padx=10)
