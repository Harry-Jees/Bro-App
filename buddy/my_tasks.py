import customtkinter as ctk
from design.components.card import BroCard
from database.queries.task_queries import get_tasks_by_buddy

class MyTasksView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        
        # Tabs for tasks
        self.tabs = ctk.CTkTabview(self, segmented_button_selected_color="#1A6FD4")
        self.tabs.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.tabs.add("Open")
        self.tabs.add("Accepted")
        self.tabs.add("In Progress")
        self.tabs.add("Accomplished")
        
        self.refresh()

    def refresh(self):
        user_id = self.master_window.current_user['user_id']
        tasks = get_tasks_by_buddy(user_id)
        
        # Clear tabs and re-populate
        # self.tabs is persistent, we just populate content inside each
        self._populate_tab(self.tabs.tab("Open"), [t for t in tasks if t['status'] == 'open'])
        self._populate_tab(self.tabs.tab("Accepted"), [t for t in tasks if t['status'] == 'accepted'])
        self._populate_tab(self.tabs.tab("In Progress"), [t for t in tasks if t['status'] == 'in_progress'])
        self._populate_tab(self.tabs.tab("Accomplished"), [t for t in tasks if t['status'] == 'accomplished'])

    def _populate_tab(self, tab, tasks):
        for widget in tab.winfo_children():
            widget.destroy()
            
        if not tasks:
            ctk.CTkLabel(tab, text="No tasks found", font=("Segoe UI", 13, "italic")).pack(pady=20)
            return
            
        for task in tasks:
            BroCard(
                tab, 
                title=task['title'], 
                subtitle=f"Category: {task['category']}", 
                body_text=f"Scheduled: {task.get('scheduled_at', 'N/A')}",
                role="buddy",
                on_click=lambda t=task: self.show_detail(t)
            ).pack(fill="x", pady=5, padx=10)

    def show_detail(self, task):
        from buddy.task_detail import TaskDetailView
        self.master_window.switch_frame(lambda master: TaskDetailView(master, task['task_id']))
