import customtkinter as ctk
from design.components.button import BroButton
from design.components.input_field import BroInput
from design.components.toast import show_toast
from design.templates.theme import FONT_HEADING, INPUT_BACKGROUND, ROLE_COLOURS, TEXT_LIGHT, TEXT_MUTED
from database.queries.task_queries import create_task
from database.task_constants import TASK_CATEGORIES, URGENCY_LEVELS

class PostTaskView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master # BaseWindow

        # Form Title
        ctk.CTkLabel(self, text="Post a New Task", font=FONT_HEADING, text_color=TEXT_LIGHT).pack(pady=(20, 10), padx=30, anchor="w")

        # Title
        self.title_input = BroInput(self, placeholder="Task Title", role="buddy")
        self.title_input.pack(pady=10, padx=30, fill="x")

        # Category
        self.category_var = ctk.StringVar(value=TASK_CATEGORIES[0])
        self.category_menu = ctk.CTkOptionMenu(
            self, values=TASK_CATEGORIES,
            variable=self.category_var, fg_color=ROLE_COLOURS["buddy"],
            button_color=ROLE_COLOURS["buddy"]
        )
        self.category_menu.pack(pady=10, padx=30, fill="x")

        # Description
        self.desc_input = ctk.CTkTextbox(self, height=100, corner_radius=6, border_width=1, border_color=TEXT_MUTED, fg_color=INPUT_BACKGROUND, text_color=TEXT_LIGHT)
        self.desc_input.pack(pady=10, padx=30, fill="x")
        self.desc_input.insert("1.0", "Task Description...")

        self.pickup_input = BroInput(self, placeholder="Primary / Pickup Location", role="buddy")
        self.pickup_input.pack(pady=10, padx=30, fill="x")

        self.drop_input = BroInput(self, placeholder="Stop / Drop Location (optional)", role="buddy")
        self.drop_input.pack(pady=10, padx=30, fill="x")

        self.urgency_var = ctk.StringVar(value="Normal")
        self.urgency_menu = ctk.CTkOptionMenu(self, values=URGENCY_LEVELS, variable=self.urgency_var, fg_color=ROLE_COLOURS["buddy"], button_color=ROLE_COLOURS["buddy"])
        self.urgency_menu.pack(pady=10, padx=30, fill="x")

        self.budget_input = BroInput(self, placeholder="Budget (₹)", role="buddy")
        self.budget_input.pack(pady=10, padx=30, fill="x")

        self.contact_input = BroInput(self, placeholder="Contact Number", role="buddy")
        self.contact_input.pack(pady=10, padx=30, fill="x")

        # Submit
        self.submit_btn = BroButton(self, text="Post Task", role="buddy", command=self.submit_task)
        self.submit_btn.pack(pady=20, padx=30, fill="x")

    def submit_task(self):
        title = self.title_input.get()
        category = self.category_var.get()
        desc = self.desc_input.get("1.0", "end-1c")
        pickup_location = self.pickup_input.get().strip()
        drop_location = self.drop_input.get().strip() or None
        urgency_level = self.urgency_var.get()
        contact_num = self.contact_input.get().strip()
        
        user = self.master_window.current_user
        
        if not title or not desc.strip() or "Task Description" in desc:
            show_toast(self.master_window, "Please fill in title and description", "error")
            return

        if not pickup_location or not contact_num:
            show_toast(self.master_window, "Primary location and contact are required", "error")
            return

        try:
            budget = float(self.budget_input.get().strip())
            if budget < 0:
                raise ValueError
        except ValueError:
            show_toast(self.master_window, "Budget must be a valid positive number", "error")
            return

        try:
            create_task(
                title=title, 
                category=category, 
                description=desc, 
                city=user['city'], 
                pickup_location=pickup_location,
                drop_location=drop_location,
                urgency_level=urgency_level,
                budget=budget,
                contact_num=contact_num,
                created_by=user['user_id']
            )
            show_toast(self.master_window, "Task posted successfully!", "success")
            self.master_window.on_navigate("Home")
        except Exception as e:
            show_toast(self.master_window, f"Error: {e}", "error")
