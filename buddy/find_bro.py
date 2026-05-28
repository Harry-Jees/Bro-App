import customtkinter as ctk
from design.components.card import BroCard
from design.components.input_field import BroInput
from database.queries.user_queries import search_users

class FindBroView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        
        ctk.CTkLabel(self, text="Find a Bro", font=("Segoe UI", 22, "bold")).pack(pady=(20, 10), padx=30, anchor="w")
        
        self.search_input = BroInput(self, placeholder="Search Bros by name or skill...", role="buddy")
        self.search_input.pack(pady=10, padx=30, fill="x")
        self.search_input.bind("<Return>", lambda e: self.perform_search())
        
        self.results_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.results_frame.pack(fill="both", expand=True, padx=20, pady=10)

    def perform_search(self):
        query = self.search_input.get()
        # Clear results
        for widget in self.results_frame.winfo_children():
            widget.destroy()
            
        bros = search_users(query, role='bro')
        for bro in bros:
            BroCard(
                self.results_frame, 
                title=bro['name'], 
                subtitle=bro['email'], 
                body_text="Click to view profile and reviews",
                role="buddy",
                on_click=lambda b=bro: self.show_profile(b)
            ).pack(fill="x", pady=5, padx=10)

    def show_profile(self, bro):
        # Implementation of profile popup
        print(f"Showing profile for {bro['name']}")
