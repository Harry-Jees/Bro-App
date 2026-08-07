import customtkinter as ctk
from design.templates.base_window import BaseWindow
from design.components.card import BroCard
from database.queries.task_queries import get_pending_driver_requests
from database.db_connection import execute_query
from design.templates.theme import FONT_HEADING, FONT_SUBHEAD, ROLE_COLOURS, SURFACE_LIGHT, TEXT_LIGHT

class DudeDashboard(BaseWindow):
    def __init__(self, master, user, role):
        super().__init__(master, user, role)

        self.nav_items = [
            "Dashboard", "All Tasks", "All Users",
            "Driver Requests", "Reviews", "Notifications",
            "My Location",
        ]
        self.setup_sidebar(self.nav_items)
        self.show_dashboard()

    # ── Dashboard ───────────────────────────────────────────

    def show_dashboard(self):
        for w in self.content_frame.winfo_children():
            w.destroy()

        ctk.CTkLabel(
            self.content_frame, text="Admin Dashboard",
            font=FONT_HEADING, text_color=ROLE_COLOURS["dude"], anchor="w",
        ).pack(pady=(30, 10), padx=30, fill="x")

        stats = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        stats.pack(fill="x", padx=30, pady=10)

        # Fetch live counts
        users = execute_query("SELECT COUNT(*) as c FROM users")
        user_count = users[0]["c"] if users else 0

        open_tasks = execute_query(
            "SELECT COUNT(*) as c FROM tasks WHERE status = %s",
            ("Open",),
        )
        open_count = open_tasks[0]["c"] if open_tasks else 0

        pending = get_pending_driver_requests()

        BroCard(stats, title="Total Users", subtitle=str(user_count),
                role="dude", width=180).pack(side="left", padx=(0, 10))
        BroCard(stats, title="Open Tasks", subtitle=str(open_count),
                role="dude", width=180).pack(side="left", padx=(0, 10))
        BroCard(stats, title="Driver Req.", subtitle=str(len(pending)),
                role="dude", width=180).pack(side="left")

        ctk.CTkLabel(
            self.content_frame, text="Platform Activity",
            font=FONT_SUBHEAD, text_color=TEXT_LIGHT,
        ).pack(padx=30, anchor="w", pady=(20, 5))

        activity = ctk.CTkScrollableFrame(
            self.content_frame, fg_color=SURFACE_LIGHT, corner_radius=10
        )
        activity.pack(fill="both", expand=True, padx=30, pady=10)

        recent = execute_query(
            "SELECT * FROM notifications ORDER BY created_at DESC LIMIT 10"
        )
        if recent:
            for n in recent:
                BroCard(
                    activity,
                    title=n["type"].replace("_", " ").capitalize(),
                    subtitle=n["created_at"].strftime("%Y-%m-%d %H:%M"),
                    body_text=n["message"],
                    role="dude",
                ).pack(fill="x", pady=3, padx=10)
        else:
            ctk.CTkLabel(
                activity, text="No recent activity.",
                font=("Segoe UI", 13, "italic"),
            ).pack(pady=20)

    # ── Navigation ──────────────────────────────────────────

    def on_navigate(self, item):
        super().on_navigate(item)
        if item == "Dashboard":
            self.show_dashboard()
        elif item == "All Tasks":
            from dude.all_tasks import AllTasksView
            self.switch_frame(AllTasksView)
        elif item == "All Users":
            from dude.all_users import AllUsersView
            self.switch_frame(AllUsersView)
        elif item == "Driver Requests":
            from dude.driver_requests import DriverRequestsView
            self.switch_frame(DriverRequestsView)
        elif item == "Reviews":
            from dude.reviews_panel import ReviewsPanelView
            self.switch_frame(ReviewsPanelView)
        elif item == "Notifications":
            from dude.dude_notifications import DudeNotificationsView
            self.switch_frame(DudeNotificationsView)
        elif item == "My Location":
            from common_pages.location_settings import LocationSettingsView
            self.switch_frame(LocationSettingsView)
