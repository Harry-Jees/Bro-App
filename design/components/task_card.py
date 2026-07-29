import customtkinter as ctk

from design.components.card import BroCard
from design.templates.theme import DANGER, ROLE_COLOURS, SUCCESS


def task_card(master, task, role="buddy", on_click=None):
    """Build a consistent task card with service and urgency metadata."""
    pickup = task.get("pickup_location") or "Not specified"
    drop = task.get("drop_location") or "Not specified"
    budget = task.get("budget", 0)
    card = BroCard(
        master,
        title=task.get("title", "Untitled task"),
        subtitle=task.get("category", "Custom Outsource Task"),
        body_text=(
            f"{pickup} → {drop}\n"
            f"Budget: ₹{budget}  |  Contact: {task.get('contact_num') or 'Not provided'}"
        ),
        role=role,
        on_click=on_click,
    )
    urgency = task.get("urgency_level", "Normal")
    urgency_color = DANGER if urgency == "Emergency" else ROLE_COLOURS.get(role, SUCCESS)
    ctk.CTkLabel(
        card.container,
        text=urgency.upper(),
        fg_color=urgency_color,
        text_color="#FFFFFF",
        corner_radius=8,
        font=("Segoe UI", 11, "bold"),
        padx=10,
        pady=3,
    ).pack(anchor="w", pady=(8, 0))
    return card
