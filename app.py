import sys

from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget

from Bro.dashboard import BroPage
from Buddy.dashboard import BuddyPage
from Dude.dashboard import DudePage
from UI.styles import STYLESHEET
from login.create_account_page import CreateAccountPage
from login.login_page import LoginPage
from login.welcome_page import WelcomePage


class BroAppWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.pages = {}
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Bro App")

        self.stack = QStackedWidget()
        self.stack.setStyleSheet("QStackedWidget { background-color: #FFFFFF; }")

        self.welcome_page = WelcomePage(self.show_login_page)
        self.login_page = LoginPage(self.open_page, self.show_create_account_page)
        self.create_account_page = CreateAccountPage(self.show_login_page)
        self.bro_page = BroPage(self.show_login_page)
        self.buddy_page = BuddyPage(self.show_login_page)
        self.dude_page = DudePage(self.show_login_page)

        self.add_page("welcome", self.welcome_page)
        self.add_page("login", self.login_page)
        self.add_page("create_account", self.create_account_page)
        self.add_page("bro", self.bro_page)
        self.add_page("buddy", self.buddy_page)
        self.add_page("dude", self.dude_page)

        self.setCentralWidget(self.stack)
        self.setGeometry(100, 100, 1280, 840)
        self.setMinimumSize(960, 640)

    def add_page(self, page_name, page_widget):
        self.pages[page_name] = page_widget
        self.stack.addWidget(page_widget)

    def open_page(self, page_name):
        if page_name != "login":
            self.reset_login_page()
        self.stack.setCurrentWidget(self.pages[page_name])

    def reset_login_page(self):
        if hasattr(self.login_page, "reset_form"):
            self.login_page.reset_form()

    def reset_create_account_page(self):
        if hasattr(self.create_account_page, "reset_form"):
            self.create_account_page.reset_form()

    def show_login_page(self):
        self.reset_login_page()
        self.reset_create_account_page()
        self.stack.setCurrentWidget(self.pages["login"])

    def show_create_account_page(self):
        self.reset_create_account_page()
        self.stack.setCurrentWidget(self.pages["create_account"])


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLESHEET)
    window = BroAppWindow()
    window.showMaximized()
    sys.exit(app.exec())
