import customtkinter as ctk
from design.templates.base_window import BaseWindow
from design.components.card import BroCard
from database.queries.task_queries import get_open_tasks_by_city

class BroHome(BaseWindow):
    def __init__(self, user, role):
        super().__init__(user, role)

        self.nav_items = [
            "Home", "Available Tasks", "My Tasks",
            "Chat", "History", "Notifications",
        ]
        self.setup_sidebar(self.nav_items)
        self.show_home()

    # ── Home screen ─────────────────────────────────────────

    def show_home(self):
        for w in self.content_frame.winfo_children():
            w.destroy()

        ctk.CTkLabel(
            self.content_frame, text="Bro Dashboard",
            font=("Segoe UI", 24, "bold"), text_color="#7B4FD4", anchor="w",
        ).pack(pady=(30, 5), padx=30, fill="x")

        ctk.CTkLabel(
            self.content_frame,
            text="Tasks Available in " + self.current_user["city"],
            font=("Segoe UI", 16), text_color="#777777", anchor="w",
        ).pack(padx=30, fill="x")

        tasks = get_open_tasks_by_city(self.current_user["city"])

        BroCard(
            self.content_frame, title="Open Tasks",
            subtitle=str(len(tasks)), role="bro", width=200,
        ).pack(pady=20, padx=30, anchor="w")

        ctk.CTkLabel(
            self.content_frame, text="Newest Tasks",
            font=("Segoe UI", 16, "bold"),
        ).pack(padx=30, anchor="w", pady=(10, 5))

        for task in tasks[:3]:
            desc = task["description"] or ""
            BroCard(
                self.content_frame,
                title=task["title"],
                subtitle=f"{task['location_from']} → {task['location_to']}",
                body_text=f"Category: {task['category']}\n{desc[:50]}...",
                role="bro",
            ).pack(fill="x", padx=30, pady=5)

    # ── Navigation ──────────────────────────────────────────

    def on_navigate(self, item):
        super().on_navigate(item)
        if item == "Home":
            self.show_home()
        elif item == "Available Tasks":
            from bro.task_list import TaskListView
            self.switch_frame(TaskListView)
        elif item == "My Tasks":
            from bro.my_tasks import BroMyTasksView
            self.switch_frame(BroMyTasksView)
        elif item == "Chat":
            from bro.bro_chat import BroChatView
            self.switch_frame(BroChatView)
        elif item == "History":
            from bro.bro_history import BroHistoryView
            self.switch_frame(BroHistoryView)
        elif item == "Notifications":
            from bro.bro_notifications import BroNotificationsView
            self.switch_frame(BroNotificationsView)
