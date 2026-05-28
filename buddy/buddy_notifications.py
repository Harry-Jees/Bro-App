from common_pages.notifications_base import NotificationsBase

class BuddyNotificationsView(NotificationsBase):
    def __init__(self, master):
        super().__init__(master, role="buddy")
