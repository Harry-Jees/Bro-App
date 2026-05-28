import customtkinter as ctk
from design.components.card import BroCard
from database.queries.task_queries import get_open_tasks_by_city

class TaskListView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        
        ctk.CTkLabel(self, text="Available Tasks", font=("Segoe UI", 22, "bold")).pack(pady=(20, 10), padx=30, anchor="w")
        
        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.refresh()

    def refresh(self):
        for widget in self.scroll.winfo_children():
            widget.destroy()
            
        tasks = get_open_tasks_by_city(self.master_window.current_user['city'])
        if not tasks:
            ctk.CTkLabel(self.scroll, text="No open tasks in your city.", font=("Segoe UI", 13, "italic")).pack(pady=20)
            return

        for task in tasks:
            BroCard(
                self.scroll,
                title=task['title'],
                subtitle=f"{task['location_from']} → {task['location_to']}",
                body_text=f"Category: {task['category']}\nScheduled: {task.get('scheduled_at', 'N/A')}",
                role="bro",
                on_click=lambda t=task: self.show_detail(t)
            ).pack(fill="x", pady=5, padx=10)

    def show_detail(self, task):
        from bro.bro_task_detail import BroTaskDetailView
        self.master_window.switch_frame(lambda master: BroTaskDetailView(master, task['task_id']))
