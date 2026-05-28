import customtkinter as ctk
from design.components.button import BroButton
from common_pages.history_base import HistoryBase
from database.queries.task_queries import get_accomplished_tasks_by_buddy
from database.queries.review_queries import check_review_exists, create_review

class BuddyHistoryView(HistoryBase):
    def __init__(self, master):
        super().__init__(master, role="buddy", title="Task History")
        self.refresh()

    def refresh(self):
        self.clear_items()
        tasks = get_accomplished_tasks_by_buddy(self.master_window.current_user["user_id"])
        if not tasks:
            self.show_empty("No accomplished tasks yet.")
            return

        for task in tasks:
            card = self.add_history_card(
                title=task['title'],
                subtitle=f"Completed: {task['created_at'].strftime('%Y-%m-%d')}",
                body_text=f"Category: {task['category']}",
            )
            
            if not check_review_exists(task['task_id']):
                BroButton(
                    card.container, text="Leave Review", role="buddy", 
                    button_type="secondary", command=lambda t=task: self.open_review_popup(t)
                ).pack(pady=(10, 0), anchor="w")

    def open_review_popup(self, task):
        # Simplistic review popup
        popup = ctk.CTkToplevel(self)
        popup.title("Review Bro")
        popup.geometry("300x400")
        
        ctk.CTkLabel(popup, text=f"Review for {task['title']}", font=("Segoe UI", 14, "bold")).pack(pady=20)
        
        rating_var = ctk.IntVar(value=5)
        ctk.CTkSlider(popup, from_=1, to=5, number_of_steps=4, variable=rating_var).pack(pady=10, padx=20, fill="x")
        ctk.CTkLabel(popup, text="Rating: 1-5").pack()
        
        comment_input = ctk.CTkTextbox(popup, height=100)
        comment_input.pack(pady=10, padx=20, fill="x")
        
        def submit():
            create_review(
                task['task_id'], 
                self.master_window.current_user['user_id'], 
                task['assigned_to'], 
                rating_var.get(), 
                comment_input.get("1.0", "end-1c")
            )
            popup.destroy()
            self.refresh()
            
        BroButton(popup, text="Submit Review", role="buddy", command=submit).pack(pady=20)
