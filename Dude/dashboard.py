from UI.dashboard_base import DashboardPage


class DudePage(DashboardPage):
    def __init__(self, on_logout, parent=None):
        super().__init__("Dude", on_logout, parent)
