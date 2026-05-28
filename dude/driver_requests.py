import customtkinter as ctk
from design.components.card import BroCard
from design.components.button import BroButton
from design.components.toast import show_toast
from database.queries.task_queries import get_pending_driver_requests, assign_driver, reject_driver_request
from database.queries.user_queries import get_user_by_id

class DriverRequestsView(ctk.CTkFrame):
    """Dude screen to manage driver requests from Buddies."""
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master

        ctk.CTkLabel(
            self, text="Driver Requests", font=("Segoe UI", 22, "bold")
        ).pack(pady=(20, 10), padx=30, anchor="w")

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=20, pady=10)

        self._refresh()

    def _refresh(self):
        for w in self.scroll.winfo_children():
            w.destroy()

        requests = get_pending_driver_requests()
        if not requests:
            ctk.CTkLabel(
                self.scroll, text="No pending driver requests.",
                font=("Segoe UI", 13, "italic"),
            ).pack(pady=20)
            return

        for req in requests:
            buddy = get_user_by_id(req["buddy_id"])
            buddy_name = buddy["name"] if buddy else "Unknown"
            card = BroCard(
                self.scroll,
                title=f"Request #{req['request_id']}",
                subtitle=f"From: {buddy_name}",
                body_text=req["description"],
                role="dude",
            )
            card.pack(fill="x", pady=5, padx=10)

            btn_frame = ctk.CTkFrame(card.container, fg_color="transparent")
            btn_frame.pack(fill="x", pady=(10, 0))

            BroButton(
                btn_frame, text="Assign Driver", role="dude",
                command=lambda r=req: self._open_assign(r),
            ).pack(side="left", padx=(0, 10))

            BroButton(
                btn_frame, text="Reject", role="dude", button_type="danger",
                command=lambda r=req: self._reject(r),
            ).pack(side="left")

    def _open_assign(self, req):
        popup = ctk.CTkToplevel(self)
        popup.title("Assign Driver")
        popup.geometry("350x250")

        ctk.CTkLabel(
            popup, text=f"Request #{req['request_id']}",
            font=("Segoe UI", 16, "bold"),
        ).pack(pady=15)

        driver_entry = ctk.CTkEntry(popup, placeholder_text="Driver name / contact")
        driver_entry.pack(pady=10, padx=30, fill="x")

        def do_assign():
            name = driver_entry.get().strip()
            if not name:
                show_toast(popup, "Enter a driver name", "error")
                return
            dude_id = self.master_window.current_user["user_id"]
            assign_driver(req["request_id"], dude_id, name)
            show_toast(self.master_window, "Driver assigned!", "success")
            popup.destroy()
            self._refresh()

        BroButton(popup, text="Assign", role="dude", command=do_assign).pack(pady=15)

    def _reject(self, req):
        dude_id = self.master_window.current_user["user_id"]
        reject_driver_request(req["request_id"], dude_id)
        show_toast(self.master_window, "Request rejected.", "warning")
        self._refresh()
