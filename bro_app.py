import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk


DB_PATH = Path(__file__).with_name("bro_app.db")


class BroDatabase:
    def __init__(self, db_path: Path):
        self.connection = sqlite3.connect(db_path)
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                details TEXT NOT NULL
            )
            """
        )
        self.connection.commit()

    def fetch_notes(self) -> list[tuple[int, str, str]]:
        cursor = self.connection.execute(
            "SELECT id, title, details FROM notes ORDER BY id DESC"
        )
        return cursor.fetchall()

    def add_note(self, title: str, details: str) -> None:
        self.connection.execute(
            "INSERT INTO notes (title, details) VALUES (?, ?)",
            (title, details),
        )
        self.connection.commit()

    def delete_note(self, note_id: int) -> None:
        self.connection.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()


class BroApp:
    def __init__(self) -> None:
        self.database = BroDatabase(DB_PATH)
        self.root = tk.Tk()
        self.root.title("Bro App")
        self.root.geometry("720x480")
        self.root.minsize(640, 420)
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.title_var = tk.StringVar()

        self.build_layout()
        self.refresh_notes()

    def build_layout(self) -> None:
        container = ttk.Frame(self.root, padding=16)
        container.pack(fill="both", expand=True)
        container.columnconfigure(0, weight=1)
        container.columnconfigure(1, weight=1)
        container.rowconfigure(1, weight=1)

        header = ttk.Label(
            container,
            text="Bro App",
            font=("Segoe UI", 20, "bold"),
        )
        header.grid(row=0, column=0, sticky="w")

        subheader = ttk.Label(
            container,
            text="Plain Python app with Tkinter and SQLite",
        )
        subheader.grid(row=0, column=1, sticky="e")

        form_frame = ttk.LabelFrame(container, text="Add Note", padding=16)
        form_frame.grid(row=1, column=0, sticky="nsew", padx=(0, 8), pady=(16, 0))
        form_frame.columnconfigure(0, weight=1)
        form_frame.rowconfigure(3, weight=1)

        ttk.Label(form_frame, text="Title").grid(row=0, column=0, sticky="w")
        self.title_entry = ttk.Entry(form_frame, textvariable=self.title_var)
        self.title_entry.grid(row=1, column=0, sticky="ew", pady=(4, 12))

        ttk.Label(form_frame, text="Details").grid(row=2, column=0, sticky="w")
        self.details_text = tk.Text(form_frame, height=10, wrap="word")
        self.details_text.grid(row=3, column=0, sticky="nsew", pady=(4, 12))

        button_row = ttk.Frame(form_frame)
        button_row.grid(row=4, column=0, sticky="ew")
        button_row.columnconfigure(0, weight=1)
        button_row.columnconfigure(1, weight=1)

        ttk.Button(button_row, text="Save Note", command=self.save_note).grid(
            row=0, column=0, sticky="ew", padx=(0, 6)
        )
        ttk.Button(button_row, text="Clear", command=self.clear_form).grid(
            row=0, column=1, sticky="ew", padx=(6, 0)
        )

        list_frame = ttk.LabelFrame(container, text="Saved Notes", padding=16)
        list_frame.grid(row=1, column=1, sticky="nsew", padx=(8, 0), pady=(16, 0))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)

        self.notes_list = tk.Listbox(list_frame, activestyle="none")
        self.notes_list.grid(row=0, column=0, sticky="nsew")
        self.notes_list.bind("<<ListboxSelect>>", self.show_selected_note)

        action_row = ttk.Frame(list_frame)
        action_row.grid(row=1, column=0, sticky="ew", pady=(12, 0))
        action_row.columnconfigure(0, weight=1)
        action_row.columnconfigure(1, weight=1)

        ttk.Button(
            action_row, text="Refresh", command=self.refresh_notes
        ).grid(row=0, column=0, sticky="ew", padx=(0, 6))
        ttk.Button(
            action_row, text="Delete Selected", command=self.delete_selected_note
        ).grid(row=0, column=1, sticky="ew", padx=(6, 0))

        self.status_label = ttk.Label(
            container,
            text="Ready",
            anchor="w",
        )
        self.status_label.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(12, 0))

        self.note_rows: list[tuple[int, str, str]] = []

    def save_note(self) -> None:
        title = self.title_var.get().strip()
        details = self.details_text.get("1.0", "end").strip()

        if not title or not details:
            messagebox.showwarning("Missing data", "Please enter both a title and details.")
            return

        self.database.add_note(title, details)
        self.clear_form()
        self.refresh_notes()
        self.status_label.config(text="Note saved to SQLite database.")

    def clear_form(self) -> None:
        self.title_var.set("")
        self.details_text.delete("1.0", "end")
        self.title_entry.focus_set()

    def refresh_notes(self) -> None:
        self.note_rows = self.database.fetch_notes()
        self.notes_list.delete(0, "end")

        for note_id, title, _details in self.note_rows:
            self.notes_list.insert("end", f"{note_id}: {title}")

        if not self.note_rows:
            self.status_label.config(text="No notes yet. Add your first one.")

    def get_selected_note(self) -> tuple[int, str, str] | None:
        selection = self.notes_list.curselection()
        if not selection:
            return None
        return self.note_rows[selection[0]]

    def show_selected_note(self, _event=None) -> None:
        note = self.get_selected_note()
        if note is None:
            return

        _note_id, title, details = note
        self.status_label.config(text=f"Selected: {title}")
        messagebox.showinfo(title, details)

    def delete_selected_note(self) -> None:
        note = self.get_selected_note()
        if note is None:
            messagebox.showinfo("No selection", "Select a note to delete.")
            return

        note_id, title, _details = note
        self.database.delete_note(note_id)
        self.refresh_notes()
        self.status_label.config(text=f"Deleted: {title}")

    def on_close(self) -> None:
        self.database.close()
        self.root.destroy()

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    BroApp().run()
