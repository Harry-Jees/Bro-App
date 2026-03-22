from UI.dashboard_base import DashboardPage


class BuddyPage(DashboardPage):
    def __init__(self, on_logout, parent=None):
        super().__init__("Buddy", on_logout, parent)
