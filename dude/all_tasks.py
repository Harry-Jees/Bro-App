import customtkinter as ctk
from design.components.card import BroCard
from database.db_connection import execute_query
from database.task_constants import TASK_STATUSES
from database.queries.user_queries import get_user_by_id

class AllTasksView(ctk.CTkFrame):
    """Admin view of every task across all cities."""
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(20, 10))

        ctk.CTkLabel(
            header, text="All Tasks", font=("Segoe UI", 22, "bold")
        ).pack(side="left")

        # Filters
        filter_frame = ctk.CTkFrame(self, fg_color="transparent")
        filter_frame.pack(fill="x", padx=30, pady=(0, 10))

        from design.templates.theme import ROLE_COLOURS

        self.city_var = ctk.StringVar(value="All")
        ctk.CTkOptionMenu(
            filter_frame, values=["All", "Metroville", "Greenwood", "Gateway City"],
            variable=self.city_var, fg_color=ROLE_COLOURS["dude"],
            button_color=ROLE_COLOURS["dude"], command=lambda _: self._refresh(),
        ).pack(side="left", padx=(0, 10))

        self.status_var = ctk.StringVar(value="All")
        ctk.CTkOptionMenu(
            filter_frame,
            values=["All"] + TASK_STATUSES,
            variable=self.status_var, fg_color=ROLE_COLOURS["dude"],
            button_color=ROLE_COLOURS["dude"], command=lambda _: self._refresh(),
        ).pack(side="left")

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=20, pady=10)

        self._refresh()

    def _refresh(self):
        for w in self.scroll.winfo_children():
            w.destroy()

        city = self.city_var.get()
        status = self.status_var.get()

        sql = "SELECT * FROM tasks WHERE 1=1"
        params = []
        if city != "All":
            sql += " AND city = %s"
            params.append(city)
        if status != "All":
            sql += " AND status = %s"
            params.append(status)
        sql += " ORDER BY created_at DESC"

        tasks = execute_query(sql, tuple(params) if params else None)
        if not tasks:
            ctk.CTkLabel(
                self.scroll, text="No tasks found.",
                font=("Segoe UI", 13, "italic"),
            ).pack(pady=20)
            return

        for t in tasks:
            buddy = get_user_by_id(t["created_by"])
            bro = get_user_by_id(t["assigned_to"]) if t["assigned_to"] else None
            buddy_name = buddy["name"] if buddy else "N/A"
            bro_name = bro["name"] if bro else "Unassigned"
            BroCard(
                self.scroll,
                title=t["title"],
                subtitle=f"{t['status'].upper()} | {t['city']}",
                body_text=(
                    f"Buddy: {buddy_name} | Bro: {bro_name}\n"
                    f"Category: {t['category']} | Urgency: {t.get('urgency_level', 'Normal')} | Budget: ₹{t.get('budget', 0)}\n"
                    f"Pickup: {t.get('pickup_location') or 'N/A'} | Drop: {t.get('drop_location') or 'N/A'}\n"
                    f"Created: {t['created_at'].strftime('%Y-%m-%d')}"
                ),
                role="dude",
            ).pack(fill="x", pady=5, padx=10)
