import customtkinter as ctk
from design.components.button import BroButton
from design.components.toast import show_toast
from database.queries.task_queries import assign_driver, reject_driver_request
from database.queries.user_queries import get_user_by_id

class AssignDriverPopup(ctk.CTkToplevel):
    """Popup for Dude to assign or reject a specific driver request."""
    def __init__(self, parent, request, dude_id, on_done=None):
        super().__init__(parent)
        self.title("Manage Driver Request")
        self.geometry("400x350")
        self.request = request
        self.dude_id = dude_id
        self.on_done = on_done

        buddy = get_user_by_id(request["buddy_id"])
        buddy_name = buddy["name"] if buddy else "Unknown"

        ctk.CTkLabel(
            self, text=f"Request #{request['request_id']}",
            font=("Segoe UI", 18, "bold"),
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            self, text=f"From: {buddy_name}", font=("Segoe UI", 14)
        ).pack()

        ctk.CTkLabel(
            self, text=request["description"],
            font=("Segoe UI", 13), wraplength=340, justify="left",
        ).pack(pady=15, padx=30)

        self.driver_entry = ctk.CTkEntry(
            self, placeholder_text="Driver name / contact"
        )
        self.driver_entry.pack(pady=10, padx=30, fill="x")

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=20)

        BroButton(
            btn_frame, text="Assign", role="dude", command=self._assign,
        ).pack(side="left", padx=(0, 10))

        BroButton(
            btn_frame, text="Reject", role="dude",
            button_type="danger", command=self._reject,
        ).pack(side="left")

    def _assign(self):
        name = self.driver_entry.get().strip()
        if not name:
            show_toast(self, "Enter driver name / contact", "error")
            return
        assign_driver(self.request["request_id"], self.dude_id, name)
        show_toast(self.master, "Driver assigned!", "success")
        self.destroy()
        if self.on_done:
            self.on_done()

    def _reject(self):
        reject_driver_request(self.request["request_id"], self.dude_id)
        show_toast(self.master, "Request rejected.", "warning")
        self.destroy()
        if self.on_done:
            self.on_done()
