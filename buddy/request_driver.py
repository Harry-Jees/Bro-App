import customtkinter as ctk
from design.components.button import BroButton
from design.components.card import BroCard
from design.components.toast import show_toast
from database.queries.task_queries import create_driver_request, get_driver_requests_by_buddy

class RequestDriverView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        
        ctk.CTkLabel(self, text="Request Personal Driver", font=("Segoe UI", 22, "bold")).pack(pady=(20, 10), padx=30, anchor="w")
        
        self.desc_input = ctk.CTkTextbox(self, height=100, corner_radius=6, border_width=1, border_color="#CCCCCC")
        self.desc_input.pack(pady=10, padx=30, fill="x")
        self.desc_input.insert("1.0", "Describe your driver need (e.g. date, time, duration, car type)...")

        self.submit_btn = BroButton(self, text="Submit Request", role="buddy", command=self.submit_request)
        self.submit_btn.pack(pady=10, padx=30, fill="x")
        
        ctk.CTkLabel(self, text="Past Requests", font=("Segoe UI", 16, "bold")).pack(pady=(20, 5), padx=30, anchor="w")
        
        self.history_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.history_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.refresh()

    def refresh(self):
        for widget in self.history_frame.winfo_children():
            widget.destroy()
            
        requests = get_driver_requests_by_buddy(self.master_window.current_user['user_id'])
        for req in requests:
            status_color = {"pending": "#D4A017", "assigned": "#2E7D32", "rejected": "#D93025"}.get(req['status'], "#777777")
            BroCard(
                self.history_frame,
                title=f"Request #{req['request_id']}",
                subtitle=req['status'].upper(),
                body_text=f"{req['description']}\nAssigned: {req['assigned_to'] or 'Waiting...'}",
                role="buddy"
            ).pack(fill="x", pady=5, padx=10)

    def submit_request(self):
        desc = self.desc_input.get("1.0", "end-1c")
        if "Describe your driver need" in desc or not desc.strip():
            show_toast(self.master_window, "Please provide details", "error")
            return
            
        create_driver_request(self.master_window.current_user['user_id'], desc)
        show_toast(self.master_window, "Request sent to admin!", "success")
        self.refresh()
