import customtkinter as ctk
from datetime import date
from design.components.card import BroCard
from database.queries.user_queries import (
    get_notifications, mark_all_notifications_read, mark_notification_read,
)
from design.templates.theme import DANGER, FONT_HEADING, PRIMARY, SUCCESS, TEXT_LIGHT, TEXT_MUTED


class NotificationsBase(ctk.CTkFrame):
    """
    Reusable base class for notification screens.
    Subclassed by buddy, bro, and dude notification views.
    """
    def __init__(self, master, role="buddy"):
        super().__init__(master, fg_color="transparent")
        self.master_window = master.master
        self.role = role

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(20, 10))

        ctk.CTkLabel(
            header, text="Notifications", font=FONT_HEADING, text_color=TEXT_LIGHT,
        ).pack(side="left")

        ctk.CTkButton(
            header, text="Mark all as read", fg_color="transparent",
            text_color=PRIMARY,
            font=("Segoe UI", 12),
            command=self._mark_all_read,
        ).pack(side="right")

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=20, pady=10)

        self._refresh()

    def _refresh(self):
        for w in self.scroll.winfo_children():
            w.destroy()

        notifs = get_notifications(self.master_window.current_user["user_id"])
        if not notifs:
            ctk.CTkLabel(
                self.scroll, text="No notifications.",
                font=("Segoe UI", 13, "italic"),
            ).pack(pady=20)
            return

        today_notifs = []
        earlier_notifs = []
        today = date.today()

        for notification in notifs:
            if notification["created_at"].date() == today:
                today_notifs.append(notification)
            else:
                earlier_notifs.append(notification)

        self._render_group("Today", today_notifs)
        self._render_group("Earlier", earlier_notifs)

    def _render_group(self, heading, notifications):
        if not notifications:
            return
        ctk.CTkLabel(
            self.scroll,
            text=heading,
            font=("Segoe UI", 14, "bold"), text_color=TEXT_LIGHT,
        ).pack(anchor="w", padx=10, pady=(12, 4))

        for notification in notifications:
            card = BroCard(
                self.scroll,
                title=notification["type"].replace("_", " ").capitalize(),
                subtitle=notification["created_at"].strftime("%Y-%m-%d %H:%M"),
                body_text=notification["message"],
                role=self.role,
            )
            card.pack(fill="x", pady=5, padx=10)
            if not notification["is_read"]:
                unread_color = self._type_colour(notification["type"])
                card.configure(border_color=unread_color, border_width=2)
                card.bind(
                    "<Button-1>",
                    lambda _e, nid=notification["notif_id"]: self._mark_one(nid),
                )
                if hasattr(card, "title_label"):
                    card.title_label.bind(
                        "<Button-1>",
                        lambda _e, nid=notification["notif_id"]: self._mark_one(nid),
                    )
                if hasattr(card, "subtitle_label"):
                    card.subtitle_label.bind(
                        "<Button-1>",
                        lambda _e, nid=notification["notif_id"]: self._mark_one(nid),
                    )
                if hasattr(card, "body_label"):
                    card.body_label.bind(
                        "<Button-1>",
                        lambda _e, nid=notification["notif_id"]: self._mark_one(nid),
                    )

    def _mark_one(self, notif_id):
        mark_notification_read(notif_id)
        self._refresh()

    def _mark_all_read(self):
        mark_all_notifications_read(self.master_window.current_user["user_id"])
        self._refresh()

    @staticmethod
    def _type_colour(ntype):
        from design.templates.theme import ROLE_COLOURS

        mapping = {
            "task_accepted": SUCCESS,
            "task_rejected": DANGER,
            "task_accomplished": PRIMARY,
            "driver_assigned": PRIMARY,
            "driver_rejected": DANGER,
            "new_review": PRIMARY,
            "new_message": TEXT_MUTED[0],
        }
        return mapping.get(ntype, BORDER_LIGHT[0])
