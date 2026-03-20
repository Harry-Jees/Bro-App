import customtkinter as ctk
import mysql.connector
from mysql.connector import Error
from tkinter import messagebox
import os
from pathlib import Path

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class MySQLDatabase:
    def __init__(self):
        self.connection = None
        self.connect()

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host="localhost",
                user="root",  # Change this to your MySQL username
                password="",  # Change this to your MySQL password
                database="bro_app_db"
            )
            if self.connection.is_connected():
                self.create_table()
                print("✅ Connected to MySQL database successfully!")
        except Error as e:
            print(f"❌ MySQL Connection Error: {e}")
            print("💡 Please ensure MySQL server is running and credentials are correct.")
            print("   1. Start MySQL service")
            print("   2. Or modify database credentials in the code")
            # Try to create database if it doesn't exist
            self.create_database()

    def create_database(self):
        try:
            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password=""
            )
            cursor = connection.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS bro_app_db")
            print("✅ Database 'bro_app_db' created successfully!")
            connection.commit()
            cursor.close()
            connection.close()
            # Now connect to the created database
            self.connect()
        except Error as e:
            print(f"❌ Failed to create database: {e}")
            print("💡 Please start MySQL server first:")
            print("   - Windows: Start MySQL from Services")
            print("   - Or run: net start mysql")
            self.connection = None  # Set to None so other methods know DB is unavailable

    def create_table(self):
        try:
            cursor = self.connection.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    details TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            self.connection.commit()
            cursor.close()
        except Error as e:
            messagebox.showerror("Database Error", f"Failed to create table: {e}")

    def fetch_notes(self):
        if not self.connection:
            print("❌ Database not available - MySQL not running")
            return []

        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT id, title, details FROM notes ORDER BY created_at DESC")
            results = cursor.fetchall()
            cursor.close()
            return results
        except Error as e:
            print(f"❌ Failed to fetch notes: {e}")
            return []

    def add_note(self, title, details):
        if not self.connection:
            print("❌ Database not available - MySQL not running")
            return False

        try:
            cursor = self.connection.cursor()
            cursor.execute("INSERT INTO notes (title, details) VALUES (%s, %s)", (title, details))
            self.connection.commit()
            cursor.close()
            return True
        except Error as e:
            print(f"❌ Failed to add note: {e}")
            return False

    def delete_note(self, note_id):
        if not self.connection:
            print("❌ Database not available - MySQL not running")
            return False

        try:
            cursor = self.connection.cursor()
            cursor.execute("DELETE FROM notes WHERE id = %s", (note_id,))
            self.connection.commit()
            cursor.close()
            return True
        except Error as e:
            print(f"❌ Failed to delete note: {e}")
            return False

    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()


class BroApp:
    def __init__(self):
        self.database = MySQLDatabase()
        self.root = ctk.CTk()
        self.root.title("Bro App - MySQL + CustomTkinter")
        self.root.geometry("900x600")

        # Create main frame
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Title
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="Bro App - Your Personal Assistant",
            font=("Arial", 24, "bold")
        )
        self.title_label.pack(pady=20)

        # Create input frame
        self.create_input_frame()

        # Create notes display frame
        self.create_notes_frame()

        # Status label with database status
        status_frame = ctk.CTkFrame(self.main_frame)
        status_frame.pack(pady=5, padx=20, fill="x")

        self.db_status_label = ctk.CTkLabel(
            status_frame,
            text="🔄 Connecting to database...",
            font=("Arial", 10)
        )
        self.db_status_label.pack(side="left", padx=10)

        self.retry_button = ctk.CTkButton(
            status_frame,
            text="Retry Connection",
            command=self.retry_database_connection,
            width=120,
            height=25,
            fg_color="orange",
            hover_color="darkorange"
        )
        self.retry_button.pack(side="right", padx=10)

        self.status_label = ctk.CTkLabel(
            status_frame,
            text="Initializing...",
            font=("Arial", 10)
        )
        self.status_label.pack(side="right", padx=10)

        # Load initial notes
        self.update_database_status()
        self.refresh_notes()

    def create_input_frame(self):
        input_frame = ctk.CTkFrame(self.main_frame)
        input_frame.pack(pady=10, padx=20, fill="x")

        # Title input
        title_label = ctk.CTkLabel(input_frame, text="Title:", font=("Arial", 12, "bold"))
        title_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.title_entry = ctk.CTkEntry(input_frame, width=300, placeholder_text="Enter note title...")
        self.title_entry.grid(row=0, column=1, padx=10, pady=5, sticky="ew")

        # Details input
        details_label = ctk.CTkLabel(input_frame, text="Details:", font=("Arial", 12, "bold"))
        details_label.grid(row=1, column=0, padx=10, pady=5, sticky="nw")
        self.details_textbox = ctk.CTkTextbox(input_frame, width=300, height=80, wrap="word")
        self.details_textbox.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

        # Buttons
        button_frame = ctk.CTkFrame(input_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)

        self.add_button = ctk.CTkButton(
            button_frame,
            text="Add Note",
            command=self.add_note,
            width=120,
            height=35
        )
        self.add_button.pack(side="left", padx=10)

        self.refresh_button = ctk.CTkButton(
            button_frame,
            text="Refresh",
            command=self.refresh_notes,
            width=120,
            height=35,
            fg_color="transparent",
            border_width=2
        )
        self.refresh_button.pack(side="left", padx=10)

        # Configure grid weights
        input_frame.grid_columnconfigure(1, weight=1)

    def create_notes_frame(self):
        # Notes display frame
        notes_frame = ctk.CTkFrame(self.main_frame)
        notes_frame.pack(pady=10, padx=20, fill="both", expand=True)

        notes_label = ctk.CTkLabel(notes_frame, text="Your Notes:", font=("Arial", 16, "bold"))
        notes_label.pack(pady=10)

        # Scrollable frame for notes
        self.scrollable_frame = ctk.CTkScrollableFrame(notes_frame, width=800, height=300)
        self.scrollable_frame.pack(pady=5, padx=20, fill="both", expand=True)

    def add_note(self):
        title = self.title_entry.get().strip()
        details = self.details_textbox.get("1.0", "end-1c").strip()

        if not title or not details:
            messagebox.showwarning("Input Error", "Please enter both title and details!")
            return

        if self.database.add_note(title, details):
            messagebox.showinfo("Success", "Note added successfully!")
            self.title_entry.delete(0, "end")
            self.details_textbox.delete("1.0", "end")
            self.refresh_notes()
            self.status_label.configure(text="Note added successfully!")
        else:
            messagebox.showerror("Database Error", "Failed to save note. Check MySQL connection.")
            self.status_label.configure(text="Failed to save note - check database connection")

    def refresh_notes(self):
        # Clear existing notes
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        notes = self.database.fetch_notes()

        if not notes:
            if self.database.connection:
                no_notes_label = ctk.CTkLabel(
                    self.scrollable_frame,
                    text="No notes yet. Add your first note above!",
                    font=("Arial", 12, "italic")
                )
                no_notes_label.pack(pady=20)
                self.status_label.configure(text="No notes found")
            else:
                error_label = ctk.CTkLabel(
                    self.scrollable_frame,
                    text="❌ Database not available\nPlease start MySQL server",
                    font=("Arial", 12, "bold"),
                    text_color="red"
                )
                error_label.pack(pady=20)
                self.status_label.configure(text="Database not connected - MySQL not running")
            return

        for note_id, title, details in notes:
            self.create_note_widget(note_id, title, details)

        self.status_label.configure(text=f"Loaded {len(notes)} notes")
        self.update_database_status()

    def create_note_widget(self, note_id, title, details):
        # Note frame
        note_frame = ctk.CTkFrame(self.scrollable_frame)
        note_frame.pack(pady=5, padx=10, fill="x")

        # Title
        title_label = ctk.CTkLabel(
            note_frame,
            text=f"📝 {title}",
            font=("Arial", 14, "bold"),
            anchor="w"
        )
        title_label.pack(pady=5, padx=10, anchor="w")

        # Details (truncated for display)
        display_details = details[:100] + "..." if len(details) > 100 else details
        details_label = ctk.CTkLabel(
            note_frame,
            text=display_details,
            font=("Arial", 11),
            anchor="w",
            wraplength=700
        )
        details_label.pack(pady=2, padx=10, anchor="w")

        # Delete button
        delete_button = ctk.CTkButton(
            note_frame,
            text="Delete",
            command=lambda: self.delete_note(note_id),
            width=80,
            height=25,
            fg_color="red",
            hover_color="darkred"
        )
        delete_button.pack(pady=5, padx=10, anchor="e")

    def update_database_status(self):
        if self.database.connection and self.database.connection.is_connected():
            self.db_status_label.configure(text="🟢 Database Connected", text_color="green")
            self.retry_button.pack_forget()  # Hide retry button when connected
        else:
            self.db_status_label.configure(text="🔴 Database Disconnected", text_color="red")
            self.retry_button.pack(side="right", padx=10)  # Show retry button when disconnected

    def retry_database_connection(self):
        self.db_status_label.configure(text="🔄 Reconnecting...")
        self.database.connect()
        self.update_database_status()
        if self.database.connection:
            self.refresh_notes()
            messagebox.showinfo("Success", "Database connection restored!")
        else:
            messagebox.showerror("Connection Failed", "Could not connect to MySQL. Please ensure MySQL server is running.")

    def run(self):
        self.root.mainloop()

    def __del__(self):
        if hasattr(self, 'database'):
            self.database.close()


if __name__ == "__main__":
    app = BroApp()
    app.run()
