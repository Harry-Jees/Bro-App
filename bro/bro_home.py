import customtkinter as ctk
from design.templates.base_window import BaseWindow
from design.components.card import BroCard
from database.queries.task_queries import get_open_tasks_by_city
from design.templates.theme import FONT_BODY, FONT_HEADING, FONT_SUBHEAD, ROLE_COLOURS, TEXT_LIGHT, TEXT_MUTED

class BroHome(BaseWindow):
    def __init__(self, master, user, role):
        super().__init__(master, user, role)

        self.nav_items = [
            "Home", "Available Tasks", "My Tasks",
            "Chat", "History", "Notifications",
            "My Location",
        ]
        self.setup_sidebar(self.nav_items)
        self.show_home()

    # ── Home screen ─────────────────────────────────────────

    def show_home(self):
        self.set_active_nav("Home")

        for w in self.content_frame.winfo_children():
            w.destroy()

        ctk.CTkLabel(
            self.content_frame, text="Bro Dashboard",
            font=FONT_HEADING, text_color=ROLE_COLOURS["bro"], anchor="w",
        ).pack(pady=(30, 5), padx=30, fill="x")

        ctk.CTkLabel(
            self.content_frame,
            text="Tasks Available Across All Locations",
            font=FONT_BODY, text_color=TEXT_MUTED, anchor="w",
        ).pack(padx=30, fill="x")

        tasks = get_open_tasks_by_city(self.current_user["city"])

        BroCard(
            self.content_frame, title="Open Tasks",
            subtitle=str(len(tasks)), role="bro", width=200,
        ).pack(pady=20, padx=30, anchor="w")

        ctk.CTkLabel(
            self.content_frame, text="Newest Tasks",
            font=FONT_SUBHEAD, text_color=TEXT_LIGHT,
        ).pack(padx=30, anchor="w", pady=(10, 5))

        for task in tasks[:3]:
            desc = task["description"] or ""
            BroCard(
                self.content_frame,
                title=task["title"],
                subtitle=f"{task.get('pickup_location') or 'Pickup not specified'} → {task.get('drop_location') or 'Drop not specified'}",
                body_text=f"Category: {task['category']}\n{desc[:50]}...",
                role="bro",
            ).pack(fill="x", padx=30, pady=5)

    # ── Navigation ──────────────────────────────────────────

    def on_navigate(self, item):
        super().on_navigate(item)
        if item == "Home":
            self.show_home()
        elif item == "Available Tasks":
            from Bro.task_list import TaskListView
            self.switch_frame(TaskListView)
        elif item == "My Tasks":
            from Bro.my_tasks import BroMyTasksView
            self.switch_frame(BroMyTasksView)
        elif item == "Chat":
            from Bro.bro_chat import BroChatView
            self.switch_frame(BroChatView)
        elif item == "History":
            from Bro.bro_history import BroHistoryView
            self.switch_frame(BroHistoryView)
        elif item == "Notifications":
            from Bro.bro_notifications import BroNotificationsView
            self.switch_frame(BroNotificationsView)
        elif item == "My Location":
            from common_pages.location_settings import LocationSettingsView
            self.switch_frame(LocationSettingsView)
