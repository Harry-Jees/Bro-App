from common_pages.notifications_base import NotificationsBase

class DudeNotificationsView(NotificationsBase):
    """Notification screen for the Dude (admin) role."""
    def __init__(self, master):
        super().__init__(master, role="dude")
