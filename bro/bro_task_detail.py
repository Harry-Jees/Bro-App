import customtkinter as ctk
from design.components.button import BroButton
from design.components.toast import show_toast
from database.queries.task_queries import get_task_by_id, accept_task
from database.queries.user_queries import get_user_by_id, create_notification
from design.templates.theme import SURFACE_LIGHT

class BroTaskDetailView(ctk.CTkFrame):
    def __init__(self, master, task_id):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        self.task_id = task_id
        
        self.task = get_task_by_id(task_id)
        if not self.task:
            ctk.CTkLabel(self, text="Task not found").pack()
            return
            
        ctk.CTkLabel(self, text=self.task['title'], font=("Segoe UI", 24, "bold")).pack(pady=(20, 5), padx=30, anchor="w")
        
        details_frame = ctk.CTkFrame(self, fg_color=SURFACE_LIGHT, corner_radius=10)
        details_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        buddy = get_user_by_id(self.task['created_by'])
        info = f"""
Buddy: {buddy['name']}
Category: {self.task['category']}
Pickup: {self.task.get('pickup_location') or 'Not specified'}
Drop: {self.task.get('drop_location') or 'Not specified'}
Urgency: {self.task.get('urgency_level', 'Normal')}
Budget: ₹{self.task.get('budget', 0)}
Contact: {self.task.get('contact_num') or 'Not provided'}
Description:
{self.task['description']}
        """
        ctk.CTkLabel(details_frame, text=info, font=("Segoe UI", 14), justify="left", anchor="nw").pack(padx=20, pady=20, fill="both")

        # Buttons
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(fill="x", padx=30, pady=20)

        if self.task['status'] == 'Open':
            BroButton(btn_frame, text="Accept Task", role="bro", command=self.handle_accept).pack(side="left", padx=(0, 10))
            BroButton(btn_frame, text="Reject", role="bro", button_type="danger", command=self.handle_reject).pack(side="left")

    def handle_accept(self):
        try:
            accept_task(self.task_id, self.master_window.current_user['user_id'])
            create_notification(self.task['created_by'], 'task_accepted', f"Your task '{self.task['title']}' was accepted by {self.master_window.current_user['name']}!")
            show_toast(self.master_window, "Task accepted!", "success")
            self.master_window.on_navigate("My Tasks")
        except Exception as e:
            show_toast(self.master_window, f"Could not accept task: {e}", "error")

    def handle_reject(self):
        self.master_window.on_navigate("Available Tasks")
