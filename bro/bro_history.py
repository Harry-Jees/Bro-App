import customtkinter as ctk
from common_pages.history_base import HistoryBase
from database.queries.task_queries import get_accomplished_tasks_by_bro
from database.queries.user_queries import get_user_by_id

class BroHistoryView(HistoryBase):
    """Read-only list of accomplished tasks for the current Bro."""
    def __init__(self, master):
        super().__init__(master, role="bro", title="Task History")
        self._refresh()

    def _refresh(self):
        self.clear_items()

        tasks = get_accomplished_tasks_by_bro(
            self.master_window.current_user["user_id"]
        )
        if not tasks:
            self.show_empty("No completed tasks yet.")
            return

        for t in tasks:
            buddy = get_user_by_id(t["created_by"])
            buddy_name = buddy["name"] if buddy else "Unknown"
            self.add_history_card(
                title=t["title"],
                subtitle=f"Buddy: {buddy_name}",
                body_text=(
                    f"Category: {t['category']}\n"
                    f"Completed: {t['created_at'].strftime('%Y-%m-%d')}"
                ),
            )
