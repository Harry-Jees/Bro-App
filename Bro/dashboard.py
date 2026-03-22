from UI.dashboard_base import DashboardPage


class BroPage(DashboardPage):
    def __init__(self, on_logout, parent=None):
        super().__init__("Bro", on_logout, parent)
