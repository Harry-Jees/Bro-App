import customtkinter as ctk
from design.components.button import BroButton
from design.templates.theme import INPUT_BACKGROUND, ROLE_COLOURS, SURFACE_DARK, SURFACE_LIGHT, TEXT_LIGHT, TEXT_MUTED
from database.queries.task_queries import get_tasks_by_buddy, get_task_by_id
from database.queries.chat_queries import get_task_chat, send_message
from database.queries.user_queries import get_user_by_id

class BuddyChatView(ctk.CTkFrame):
    """Task-scoped chat — Buddy can only chat about tasks that have an assigned Bro."""
    def __init__(self, master, task_id=None):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        self.selected_task = None
        self.poll_id = None
        self._preselect_task_id = task_id

        ctk.CTkLabel(self, text="Task Chat", font=("Segoe UI", 22, "bold")).pack(
            pady=(20, 10), padx=30, anchor="w"
        )

        self.paned = ctk.CTkFrame(self, fg_color=SURFACE_LIGHT, corner_radius=10)
        self.paned.pack(fill="both", expand=True, padx=30, pady=10)

        self.left = ctk.CTkScrollableFrame(self.paned, width=200, fg_color=SURFACE_DARK)
        self.left.pack(side="left", fill="y")

        self.right = ctk.CTkFrame(self.paned, fg_color=SURFACE_LIGHT)
        self.right.pack(side="left", fill="both", expand=True)

        self.header_label = ctk.CTkLabel(
            self.right, text="Select a task to begin chat",
            font=("Segoe UI", 14, "bold"), text_color=ROLE_COLOURS["buddy"]
        )
        self.header_label.pack(pady=10)

        self.msg_display = ctk.CTkTextbox(self.right, state="disabled")
        self.msg_display.pack(fill="both", expand=True, padx=10, pady=(0, 5))

        self.input_bar = ctk.CTkFrame(self.right, fg_color="transparent")
        self.input_bar.pack(fill="x", padx=10, pady=(0, 10))
        self.entry = ctk.CTkEntry(
            self.input_bar, fg_color=INPUT_BACKGROUND, text_color=TEXT_LIGHT,
            placeholder_text_color=TEXT_MUTED, font=("Segoe UI", 13),
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.entry.bind("<Return>", lambda e: self._send())
        self.send_btn = BroButton(
            self.input_bar, text="Send", role="buddy", width=70, command=self._send
        )
        self.send_btn.pack(side="left")

        self._load_tasks()

    def _load_tasks(self):
        tasks = get_tasks_by_buddy(self.master_window.current_user["user_id"])
        active = [t for t in tasks if t["status"] == "Assigned" and t.get("assigned_to")]
        for t in active:
            bro = get_user_by_id(t["assigned_to"])
            if not bro:
                continue
            btn = ctk.CTkButton(
                self.left, text=f"{t['title']}\n{bro['name']}",
                fg_color="transparent", text_color=TEXT_LIGHT,
                hover_color=SURFACE_DARK, anchor="w", height=50,
                command=lambda tid=t["task_id"], b=bro: self._select(tid, b),
            )
            btn.pack(fill="x", pady=2)
            if self._preselect_task_id == t["task_id"]:
                self._select(t["task_id"], bro)

    def _select(self, task_id, bro):
        self.selected_task = task_id
        self.header_label.configure(text=f"Chat with {bro['name']}")
        self._refresh_messages()

    def _refresh_messages(self):
        if self.selected_task is None:
            return
        msgs = get_task_chat(self.selected_task)
        self.msg_display.configure(state="normal")
        self.msg_display.delete("1.0", "end")
        me = self.master_window.current_user["user_id"]
        for m in msgs:
            tag = "You" if m["sender_id"] == me else "Bro"
            self.msg_display.insert("end", f"[{tag}] {m['message']}\n")
        self.msg_display.configure(state="disabled")
        self.msg_display.see("end")
        if self.poll_id:
            self.after_cancel(self.poll_id)
        self.poll_id = self.after(5000, self._refresh_messages)

    def _send(self):
        if self.selected_task is None:
            return
        text = self.entry.get().strip()
        if not text:
            return
        task = get_task_by_id(self.selected_task)
        send_message(
            self.master_window.current_user["user_id"],
            task["assigned_to"], text, self.selected_task,
        )
        self.entry.delete(0, "end")
        self._refresh_messages()

    def destroy(self):
        if self.poll_id:
            self.after_cancel(self.poll_id)
        super().destroy()
