from common_pages.notifications_base import NotificationsBase

class BroNotificationsView(NotificationsBase):
    """Notification screen for the Bro role."""
    def __init__(self, master):
        super().__init__(master, role="bro")
