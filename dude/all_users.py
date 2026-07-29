import customtkinter as ctk
from design.components.card import BroCard
from database.queries.user_queries import get_all_users_by_role, get_bro_details

class AllUsersView(ctk.CTkFrame):
    """Admin view of all registered users, tabbed by role."""
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master

        ctk.CTkLabel(
            self, text="All Users", font=("Segoe UI", 22, "bold")
        ).pack(pady=(20, 10), padx=30, anchor="w")

        from design.templates.theme import ROLE_COLOURS

        self.tabs = ctk.CTkTabview(
            self, segmented_button_selected_color=ROLE_COLOURS["dude"]
        )
        self.tabs.pack(fill="both", expand=True, padx=20, pady=10)

        self.tabs.add("Buddies")
        self.tabs.add("Bros")
        self.tabs.add("Dudes")

        self._populate("Buddies", "buddy")
        self._populate("Bros", "bro")
        self._populate("Dudes", "dude")

    def _populate(self, tab_name, role):
        tab = self.tabs.tab(tab_name)
        scroll = ctk.CTkScrollableFrame(tab, fg_color="transparent")
        scroll.pack(fill="both", expand=True)

        users = get_all_users_by_role(role)
        if not users:
            ctk.CTkLabel(
                scroll, text=f"No {role}s registered.",
                font=("Segoe UI", 13, "italic"),
            ).pack(pady=20)
            return

        for u in users:
            extra = ""
            if role == "bro":
                details = get_bro_details(u["user_id"])
                if details:
                    extra = f"Rating: {details['rating']} | Skills: {details.get('skills', 'N/A')}"

            BroCard(
                scroll,
                title=u["name"],
                subtitle=f"{u['email']} | {u['city']}",
                body_text=extra if extra else f"Joined: {u['created_at'].strftime('%Y-%m-%d')}",
                role="dude",
                on_click=lambda user=u: self._show_profile(user),
            ).pack(fill="x", pady=5, padx=10)

    def _show_profile(self, user):
        popup = ctk.CTkToplevel(self)
        popup.title(f"Profile — {user['name']}")
        popup.geometry("400x300")

        ctk.CTkLabel(
            popup, text=user["name"], font=("Segoe UI", 20, "bold")
        ).pack(pady=(20, 5))
        ctk.CTkLabel(popup, text=user["email"]).pack()
        ctk.CTkLabel(popup, text=f"Role: {user['role'].upper()}").pack()
        ctk.CTkLabel(popup, text=f"City: {user['city']}").pack()
        ctk.CTkLabel(
            popup, text=f"Joined: {user['created_at'].strftime('%Y-%m-%d')}"
        ).pack(pady=10)

        if user["role"] == "bro":
            details = get_bro_details(user["user_id"])
            if details:
                ctk.CTkLabel(
                    popup, text=f"⭐ Rating: {details['rating']}",
                    font=("Segoe UI", 14, "bold"),
                ).pack()
