import sys

# Import the necessary PyQt5 tools to build our main window
from PyQt5.QtWidgets import QApplication, QMainWindow, QStackedWidget

# Import all the different pages (screens) of our app
from Bro.dashboard import BroPage
from Buddy.dashboard import BuddyPage
from Dude.dashboard import DudePage
from UI.styles import STYLESHEET
from login.create_account_page import CreateAccountPage
from login.login_page import LoginPage
from login.welcome_page import WelcomePage


# We use a class to represent our main application window.
# Think of QMainWindow as the main frame or "box" that holds everything.
class BroAppWindow(QMainWindow):
    def __init__(self):
        super().__init__()  # This sets up the basic window features

        # A dictionary to keep track of our pages by their name
        self.pages = {}

        # Call our function to set up the user interface (UI)
        self.init_ui()

    def init_ui(self):
        # 1. Set the title of the window
        self.setWindowTitle("Bro App")

        # 2. Create a Stacked Widget (Our "deck of cards" that holds the pages)
        self.stack = QStackedWidget()
        self.stack.setStyleSheet("QStackedWidget { background-color: #FFFFFF; }")

        # 3. Create instances (copies) of all our pages.
        # We pass our functions (like self.show_login_page) into them so they 
        # know how to tell the main window to switch screens when buttons are clicked.
        self.welcome_page = WelcomePage(self.show_login_page)
        self.login_page = LoginPage(self.open_page, self.show_create_account_page)
        self.create_account_page = CreateAccountPage(self.show_login_page)
        self.bro_page = BroPage(self.show_login_page)
        self.buddy_page = BuddyPage(self.show_login_page)
        self.dude_page = DudePage(self.show_login_page)

        # 4. Add all these pages to our "deck" (the stack)
        self.add_page("welcome", self.welcome_page)
        self.add_page("login", self.login_page)
        self.add_page("create_account", self.create_account_page)
        self.add_page("bro", self.bro_page)
        self.add_page("buddy", self.buddy_page)
        self.add_page("dude", self.dude_page)

        # 5. Put the stack inside our main window
        self.setCentralWidget(self.stack)
        
        # 6. Set the starting size of the window (x, y, width, height)
        self.setGeometry(100, 100, 1280, 840)
        self.setMinimumSize(960, 640)

    # A helper function to add a page to the stack and save it in our dictionary
    def add_page(self, page_name, page_widget):
        self.pages[page_name] = page_widget
        self.stack.addWidget(page_widget)

    # Function to change the currently visible page
    def open_page(self, page_name):
        # If we are leaving the login page, clear its text boxes
        if page_name != "login":
            self.login_page.reset_form()
            
        # Bring the requested page to the front
        page_to_show = self.pages[page_name]
        self.stack.setCurrentWidget(page_to_show)

    # Function specifically to show the login page
    def show_login_page(self):
        # Clear out the text forms before showing them
        self.login_page.reset_form()
        self.create_account_page.reset_form()
        
        # Show the login page
        self.stack.setCurrentWidget(self.pages["login"])

    # Function specifically to show the create account page
    def show_create_account_page(self):
        # Clear out the form before showing it
        self.create_account_page.reset_form()
        
        # Show the create account page
        self.stack.setCurrentWidget(self.pages["create_account"])


# This is where the program actually starts running when you hit "Run"
if __name__ == "__main__":
    # Create the application
    app = QApplication(sys.argv)
    # Apply our custom colors and styles
    app.setStyleSheet(STYLESHEET)
    # Create our main window and show it
    window = BroAppWindow()
    window.showMaximized()
    # Keep the application running until the user closes it
    sys.exit(app.exec())
