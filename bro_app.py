import customtkinter as ctk

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"


class BroApp:
    def __init__(self):
        # Create the main window
        self.root = ctk.CTk()
        self.root.title("Bro App - Hello World")
        self.root.geometry("400x300")

        # Create main frame
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Title label
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="Hello World!",
            font=("Arial", 24, "bold")
        )
        self.title_label.pack(pady=30)

        # Subtitle label
        self.subtitle_label = ctk.CTkLabel(
            self.main_frame,
            text="Welcome to Bro App",
            font=("Arial", 14)
        )
        self.subtitle_label.pack(pady=10)

        # Button
        self.hello_button = ctk.CTkButton(
            self.main_frame,
            text="Click Me!",
            command=self.say_hello,
            width=120,
            height=40
        )
        self.hello_button.pack(pady=20)

        # Status label
        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="Ready to go!",
            font=("Arial", 10)
        )
        self.status_label.pack(pady=10)

    def say_hello(self):
        self.status_label.configure(text="Hello! You clicked the button! 🎉")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = BroApp()
    app.run()
