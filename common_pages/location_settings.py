import customtkinter as ctk

from database.queries.user_queries import update_user_city
from design.components.button import BroButton
from design.components.toast import show_toast
from design.templates.theme import FONT_HEADING, ROLE_COLOURS, SURFACE_LIGHT, TEXT_LIGHT, TEXT_MUTED


class LocationSettingsView(ctk.CTkFrame):
    """Allow any authenticated role to update their active city."""

    CITIES = ["Metroville", "Greenwood", "Gateway City"]

    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        user = self.master_window.current_user
        role = self.master_window.current_role
        role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])

        ctk.CTkLabel(
            self,
            text="My Location",
            font=FONT_HEADING,
            text_color=TEXT_LIGHT,
        ).pack(pady=(35, 8), padx=30, anchor="w")
        ctk.CTkLabel(
            self,
            text="Choose the city where you currently want to offer or request services.",
            text_color=TEXT_MUTED,
        ).pack(padx=30, anchor="w")

        card = ctk.CTkFrame(self, fg_color=SURFACE_LIGHT, corner_radius=12)
        card.pack(fill="x", padx=30, pady=25)

        ctk.CTkLabel(
            card,
            text=f"Current location: {user.get('city', 'Metroville')}",
            text_color=TEXT_LIGHT,
        ).pack(padx=25, pady=(25, 10), anchor="w")

        self.city_var = ctk.StringVar(value=user.get("city", "Metroville"))
        ctk.CTkOptionMenu(
            card,
            values=self.CITIES,
            variable=self.city_var,
            fg_color=role_color,
            button_color=role_color,
            width=260,
        ).pack(padx=25, pady=10, anchor="w")

        BroButton(
            card,
            text="Save Location",
            role=role,
            command=self.save_location,
        ).pack(padx=25, pady=(10, 25), anchor="w")

    def save_location(self):
        city = self.city_var.get()
        user_id = self.master_window.current_user["user_id"]
        if update_user_city(user_id, city):
            self.master_window.current_user["city"] = city
            if self.master_window.sidebar:
                self.master_window.sidebar.user_label.configure(
                    text=self.master_window.current_user.get("name", "User")
                )
                self.master_window.sidebar.location_label.configure(
                    text=f"Location: {city}"
                )
            show_toast(self.master_window, f"Location updated to {city}", "success")
        else:
            show_toast(self.master_window, "Could not update location", "error")
