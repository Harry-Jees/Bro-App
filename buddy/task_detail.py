import customtkinter as ctk
from design.components.button import BroButton
from design.components.toast import show_toast
from database.queries.task_queries import get_task_by_id, set_buddy_done
from database.queries.user_queries import get_user_by_id, create_notification
from buddy.buddy_chat import BuddyChatView
from design.templates.theme import SURFACE_LIGHT

class TaskDetailView(ctk.CTkFrame):
    def __init__(self, master, task_id):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        self.task_id = task_id

        self.task = get_task_by_id(task_id)
        if not self.task:
            ctk.CTkLabel(self, text="Task not found.").pack(pady=20)
            return

        self._build_ui()

    def _build_ui(self):
        ctk.CTkLabel(
            self,
            text=self.task['title'],
            font=("Segoe UI", 24, "bold"),
        ).pack(pady=(20, 5), padx=30, anchor="w")

        from design.templates.theme import ROLE_COLOURS

        ctk.CTkLabel(
            self,
            text=self.task['status'].replace('_', ' ').title(),
            font=("Segoe UI", 12, "bold"),
            text_color=ROLE_COLOURS["buddy"],
        ).pack(padx=30, anchor="w")

        details_frame = ctk.CTkFrame(self, fg_color=SURFACE_LIGHT, corner_radius=10)
        details_frame.pack(fill="both", expand=True, padx=30, pady=20)

        assigned_bro = None
        if self.task.get('assigned_to'):
            assigned_bro = get_user_by_id(self.task['assigned_to'])

        info_text = f"""
Category: {self.task['category']}
Pickup: {self.task.get('pickup_location') or 'Not specified'}
Drop: {self.task.get('drop_location') or 'Not specified'}
Urgency: {self.task.get('urgency_level', 'Normal')}
Budget: ₹{self.task.get('budget', 0)}
Contact: {self.task.get('contact_num') or 'Not provided'}
City: {self.task['city']}
Description:
{self.task['description']}
"""

        if assigned_bro:
            info_text = f"Bro: {assigned_bro['name']}\n" + info_text

        ctk.CTkLabel(
            details_frame,
            text=info_text,
            font=("Segoe UI", 14),
            justify="left",
            anchor="nw",
        ).pack(padx=20, pady=20, fill="both")

        if assigned_bro:
            ctk.CTkLabel(
                self,
                text=f"Assigned Bro: {assigned_bro['name']}",
                font=("Segoe UI", 14, "bold"),
            ).pack(padx=30, anchor="w")

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(fill="x", padx=30, pady=20)

        if self.task['status'] == 'Assigned':
            BroButton(
                btn_frame,
                text="Mark Task Done",
                role="buddy",
                command=self.mark_done,
            ).pack(side="left", padx=(0, 10))

        if assigned_bro:
            BroButton(
                btn_frame,
                text="Chat with Bro",
                role="buddy",
                button_type="secondary",
                command=self.open_chat,
            ).pack(side="left")
        else:
            ctk.CTkLabel(
                btn_frame,
                text="No Bro assigned yet.",
                font=("Segoe UI", 13, "italic"),
            ).pack(side="left")

    def mark_done(self):
        set_buddy_done(self.task_id)
        if self.task.get('assigned_to'):
            create_notification(
                self.task['assigned_to'],
                'task_accomplished',
                f"Buddy {self.master_window.current_user['name']} marked '{self.task['title']}' as done.",
            )
        show_toast(self.master_window, "Waiting for Bro to confirm payment.", "info")
        self.master_window.on_navigate("My Tasks")

    def open_chat(self):
        self.master_window.switch_frame(lambda master: BuddyChatView(master, task_id=self.task_id))
