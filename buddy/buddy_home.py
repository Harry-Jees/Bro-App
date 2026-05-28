import customtkinter as ctk
from design.templates.base_window import BaseWindow
from design.components.card import BroCard
from design.components.button import BroButton
from database.queries.task_queries import get_tasks_by_buddy

class BuddyHome(BaseWindow):
    def __init__(self, user, role):
        super().__init__(user, role)

        self.nav_items = [
            "Home", "Post Task", "My Tasks", "Find Bro",
            "Request Driver", "Chat", "History", "Notifications",
        ]
        self.setup_sidebar(self.nav_items)
        self.show_home()

    # ── Home screen ─────────────────────────────────────────

    def show_home(self):
        for w in self.content_frame.winfo_children():
            w.destroy()

        ctk.CTkLabel(
            self.content_frame,
            text="Welcome, " + self.current_user["name"],
            font=("Segoe UI", 24, "bold"), text_color="#2C2C2C", anchor="w",
        ).pack(pady=(30, 10), padx=30, fill="x")

        stats = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        stats.pack(fill="x", padx=30, pady=10)

        tasks = get_tasks_by_buddy(self.current_user["user_id"])
        open_n = len([t for t in tasks if t["status"] == "open"])
        active_n = len([t for t in tasks if t["status"] in ("accepted", "in_progress")])

        BroCard(stats, title="Open Tasks", subtitle=str(open_n),
                role="buddy", width=150).pack(side="left", padx=(0, 10))
        BroCard(stats, title="Active Tasks", subtitle=str(active_n),
                role="buddy", width=150).pack(side="left")

        BroButton(
            self.content_frame, text="+ Post a New Task",
            command=lambda: self.on_navigate("Post Task"),
            role="buddy", width=200,
        ).pack(pady=20, padx=30, anchor="w")

        ctk.CTkLabel(
            self.content_frame, text="Recent Activity",
            font=("Segoe UI", 16, "bold"),
        ).pack(padx=30, anchor="w", pady=(10, 5))

        for task in tasks[:5]:
            BroCard(
                self.content_frame,
                title=task["title"],
                subtitle=task["status"].upper(),
                body_text=(
                    f"Category: {task['category']} | "
                    f"Created: {task['created_at'].strftime('%Y-%m-%d')}"
                ),
                role="buddy",
            ).pack(fill="x", padx=30, pady=5)

    # ── Navigation ──────────────────────────────────────────

    def on_navigate(self, item):
        super().on_navigate(item)
        if item == "Home":
            self.show_home()
        elif item == "Post Task":
            from buddy.post_task import PostTaskView
            self.switch_frame(PostTaskView)
        elif item == "My Tasks":
            from buddy.my_tasks import MyTasksView
            self.switch_frame(MyTasksView)
        elif item == "Find Bro":
            from buddy.find_bro import FindBroView
            self.switch_frame(FindBroView)
        elif item == "Request Driver":
            from buddy.request_driver import RequestDriverView
            self.switch_frame(RequestDriverView)
        elif item == "Chat":
            from buddy.buddy_chat import BuddyChatView
            self.switch_frame(BuddyChatView)
        elif item == "History":
            from buddy.buddy_history import BuddyHistoryView
            self.switch_frame(BuddyHistoryView)
        elif item == "Notifications":
            from buddy.buddy_notifications import BuddyNotificationsView
            self.switch_frame(BuddyNotificationsView)
