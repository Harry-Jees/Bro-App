import customtkinter as ctk
from design.components.button import BroButton
from design.components.input_field import BroInput
from design.components.toast import show_toast
from design.templates.theme import ROLE_COLOURS
from database.queries.task_queries import create_task

class PostTaskView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master # BaseWindow

        # Form Title
        ctk.CTkLabel(self, text="Post a New Task", font=("Segoe UI", 22, "bold")).pack(pady=(20, 10), padx=30, anchor="w")

        # Title
        self.title_input = BroInput(self, placeholder="Task Title", role="buddy")
        self.title_input.pack(pady=10, padx=30, fill="x")

        # Category
        self.category_var = ctk.StringVar(value="errand")
        self.category_menu = ctk.CTkOptionMenu(
            self, values=["errand", "transport", "lifestyle", "home_assist", "custom"],
            variable=self.category_var, fg_color=ROLE_COLOURS["buddy"],
            button_color=ROLE_COLOURS["buddy"]
        )
        self.category_menu.pack(pady=10, padx=30, fill="x")

        # Description
        self.desc_input = ctk.CTkTextbox(self, height=100, corner_radius=6, border_width=1, border_color="#CCCCCC")
        self.desc_input.pack(pady=10, padx=30, fill="x")
        self.desc_input.insert("1.0", "Task Description...")

        # Locations (Placeholder logic for map integration later)
        self.loc_from_var = ctk.StringVar(value="Select Pickup")
        self.loc_from_menu = ctk.CTkOptionMenu(
            self, values=["Hospital", "Mall", "Park", "Apartments", "Grocery Shop", "House", "ATM", "Hotel", "Restaurant", "Colony"],
            variable=self.loc_from_var, fg_color="#F0F0F0", text_color="#2C2C2C"
        )
        self.loc_from_menu.pack(pady=10, padx=30, fill="x")

        self.loc_to_var = ctk.StringVar(value="Select Dropoff")
        self.loc_to_menu = ctk.CTkOptionMenu(
            self, values=["Hospital", "Mall", "Park", "Apartments", "Grocery Shop", "House", "ATM", "Hotel", "Restaurant", "Colony"],
            variable=self.loc_to_var, fg_color="#F0F0F0", text_color="#2C2C2C"
        )
        self.loc_to_menu.pack(pady=10, padx=30, fill="x")

        # Submit
        self.submit_btn = BroButton(self, text="Post Task", role="buddy", command=self.submit_task)
        self.submit_btn.pack(pady=20, padx=30, fill="x")

    def submit_task(self):
        title = self.title_input.get()
        category = self.category_var.get()
        desc = self.desc_input.get("1.0", "end-1c")
        loc_from = self.loc_from_var.get()
        loc_to = self.loc_to_var.get()
        
        user = self.master_window.current_user
        
        if not title or "Task Description" in desc:
            show_toast(self.master_window, "Please fill in title and description", "error")
            return

        try:
            create_task(
                title=title, 
                category=category, 
                description=desc, 
                city=user['city'], 
                loc_from=loc_from, 
                loc_to=loc_to, 
                scheduled_at=None, # TBD: Date picker
                created_by=user['user_id']
            )
            show_toast(self.master_window, "Task posted successfully!", "success")
            self.master_window.show_home()
        except Exception as e:
            show_toast(self.master_window, f"Error: {e}", "error")
