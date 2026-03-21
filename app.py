import customtkinter as ctk

# Set appearance mode
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Create the main window
root = ctk.CTk()
root.title("Bro App")
root.geometry("300x200")

# Create a label that says "hi"
label = ctk.CTkLabel(root, text="hi", font=("Arial", 48, "bold"))
label.pack(pady=50)

# Start the app

root.mainloop()