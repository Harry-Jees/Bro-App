import customtkinter as ctk
from design.components.card import BroCard
from design.components.input_field import BroInput
from database.queries.user_queries import search_users, get_bro_details
from database.queries.review_queries import get_reviews_for_bro

class FindBroView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master

        ctk.CTkLabel(self, text="Find a Bro", font=("Segoe UI", 22, "bold")).pack(pady=(20, 10), padx=30, anchor="w")

        self.search_input = BroInput(self, placeholder="Search Bros by name or skill...", role="buddy")
        self.search_input.pack(pady=10, padx=30, fill="x")
        self.search_input.bind("<Return>", lambda e: self.perform_search())

        self.results_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.results_frame.pack(fill="both", expand=True, padx=20, pady=10)

    def perform_search(self):
        query = self.search_input.get()
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        bros = search_users(query, role='bro')
        if not bros:
            ctk.CTkLabel(
                self.results_frame, text="No Bros found.",
                font=("Segoe UI", 13, "italic"),
            ).pack(pady=20)
            return

        for bro in bros:
            BroCard(
                self.results_frame,
                title=bro['name'],
                subtitle=bro['email'],
                body_text="Click to view profile and reviews",
                role="buddy",
                on_click=lambda b=bro: self.show_profile(b)
            ).pack(fill="x", pady=5, padx=10)

    def show_profile(self, bro):
        popup = ctk.CTkToplevel(self)
        popup.title(f"Profile — {bro['name']}")
        popup.geometry("420x420")

        ctk.CTkLabel(
            popup, text=bro["name"], font=("Segoe UI", 20, "bold")
        ).pack(pady=(20, 5))
        ctk.CTkLabel(popup, text=bro["email"]).pack()
        ctk.CTkLabel(popup, text=f"City: {bro['city']}").pack(pady=(0, 10))

        details = get_bro_details(bro["user_id"])
        if details:
            ctk.CTkLabel(
                popup, text=f"⭐ Rating: {details.get('rating', 0)}",
                font=("Segoe UI", 14, "bold"),
            ).pack()
            ctk.CTkLabel(
                popup, text=f"Skills: {details.get('skills') or 'Not specified'}",
                wraplength=360,
            ).pack(pady=(0, 10))

        ctk.CTkLabel(
            popup, text="Recent Reviews", font=("Segoe UI", 14, "bold")
        ).pack(pady=(10, 5))

        reviews_frame = ctk.CTkScrollableFrame(popup, width=380, height=180)
        reviews_frame.pack(padx=15, pady=(0, 15), fill="both", expand=True)

        reviews = get_reviews_for_bro(bro["user_id"])
        if not reviews:
            ctk.CTkLabel(
                reviews_frame, text="No reviews yet.", font=("Segoe UI", 12, "italic"),
            ).pack(pady=10)
        else:
            for r in reviews:
                stars = "⭐" * r["rating"]
                ctk.CTkLabel(
                    reviews_frame, text=f"{stars}  {r.get('comment', '')}",
                    wraplength=340, justify="left", anchor="w",
                ).pack(fill="x", pady=4, padx=5)
