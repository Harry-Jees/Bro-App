import customtkinter as ctk
from design.components.card import BroCard
from design.components.task_card import task_card
from design.components.button import BroButton
from database.queries.task_queries import get_tasks_by_bro, set_bro_paid

class BroMyTasksView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        
        from design.templates.theme import ROLE_COLOURS

        self.tabs = ctk.CTkTabview(self, segmented_button_selected_color=ROLE_COLOURS["bro"])
        self.tabs.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.tabs.add("Active")
        self.tabs.add("Accomplished")
        
        self.refresh()

    def refresh(self):
        user_id = self.master_window.current_user['user_id']
        tasks = get_tasks_by_bro(user_id)
        
        self._populate_tab(self.tabs.tab("Active"), [t for t in tasks if t['status'] != 'Completed'])
        self._populate_tab(self.tabs.tab("Accomplished"), [t for t in tasks if t['status'] == 'Completed'])

    def _populate_tab(self, tab, tasks):
        for widget in tab.winfo_children():
            widget.destroy()
            
        for task in tasks:
            card = task_card(tab, task, role="bro")
            card.pack(fill="x", pady=5, padx=10)
            
            if task['status'] == 'Assigned':
                BroButton(card.container, text="Confirm Payment Received", role="bro", command=lambda t=task: self.mark_paid(t)).pack(pady=(10, 0), anchor="w")

    def mark_paid(self, task):
        set_bro_paid(task['task_id'])
        from design.components.toast import show_toast
        show_toast(self.master_window, "Payment confirmed!", "success")
        self.refresh()
