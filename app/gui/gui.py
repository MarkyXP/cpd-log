import tkinter as tk
from tkinter import ttk

from PIL import Image, ImageTk
from tkinterdnd2 import DND_FILES, TkinterDnD

from app.core.config import CONFIG
from app.db import db as DATABASE


class App(TkinterDnD.Tk):
    def __init__(self):
        super().__init__()
        self.title("CPD Log")
        self.geometry("500x500")
        self.current_item_index = -1
        self.load_from_database()
        self.create_widgets()

    def create_widgets(self):
        # ---------------------------------------------------------------------
        # * Back / Forward Navigation
        # ---------------------------------------------------------------------
        self.nav_frame = tk.Frame(self)
        self.nav_frame.pack(pady=10)

        self.left_arrow = tk.Button(self.nav_frame, text="<", command=self.prev_item)
        self.left_arrow.grid(row=0, column=0, padx=4)

        self.item_index = tk.Label(
            self.nav_frame, text=f"Viewing Log: {self.current_item_index}"
        )
        self.item_index.grid(row=0, column=1, padx=4)

        self.right_arrow = tk.Button(self.nav_frame, text=">", command=self.next_item)
        self.right_arrow.grid(row=0, column=2, padx=4)

        # ---------------------------------------------------------------------
        # * Categories & Activities Drop Downs
        # ---------------------------------------------------------------------
        # Dropdown 1
        self.options_frame = tk.Frame(self)
        self.options_frame.pack(pady=0, fill=tk.X, expand=True)
        self.dropdown1_label = tk.Label(self.options_frame, text="Category:")
        self.dropdown1_label.grid(row=0, column=0, padx=4)

        self.dropdown1 = ttk.Combobox(
            master=self.options_frame,
            values=[cat.name for cat in CONFIG.CPD_Categories],
        )
        self.dropdown1.grid(row=1, column=1, padx=4, sticky="ew")

        # Dropdown 2
        self.dropdown2_label = tk.Label(self.options_frame, text="Activity:")
        self.dropdown2_label.grid(row=1, column=0, padx=4)

        self.dropdown2 = ttk.Combobox(
            master=self.options_frame,
            values=[act.name for act in CONFIG.CPD_Activity_Types],
        )
        self.dropdown2.grid(row=0, column=1, padx=4, sticky="ew")

        self.options_frame.grid_columnconfigure(1, weight=1)

        # ---------------------------------------------------------------------
        # * Text Input
        # ---------------------------------------------------------------------
        self.text_label = tk.Label(self, text="Text Field:")
        self.text_label.pack(pady=5)

        self.text_field = tk.Text(
            self, height=6, wrap=tk.WORD, width=50
        )  # Multiline Text widget
        self.text_field.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # Attachment Field (Drag-and-drop area)
        self.attach_label = tk.Label(self, text="Evidence (Drag & Drop Files Here):")
        self.attach_label.pack(pady=10)

        self.attach_area = tk.Label(
            self, text="Drop files here", relief="solid", width=40, height=5
        )
        self.attach_area.pack(pady=5)

        # Enable drag-and-drop functionality
        self.attach_area.drop_target_register(DND_FILES)
        self.attach_area.dnd_bind("<<Drop>>", self.on_file_drop)

        # ---------------------------------------------------------------------
        # * Save
        # ---------------------------------------------------------------------
        self.save = tk.Button(self, text="Submit", command=self.on_save)
        self.save.pack(pady=4)

    def prev_item(self):
        """Navigate to the previous item in the list."""
        self.current_item_index = (self.current_item_index - 1 + self.items_count) % (
            self.items_count + 1
        )

    def next_item(self):
        """Navigate to the next item in the list."""
        self.current_item_index = (self.current_item_index + 1) % (self.items_count + 1)
        self.refresh()

    def refresh(self):
        self.item_index.config(text=f"Viewing Log: {self.current_item_index}")
        self.load_from_database()

    def load_from_database(self):
        # Sample data for database items
        self.items_count = DATABASE.get_log_count()
        if self.current_item_index < 0:
            self.current_item_index = self.items_count + 1
        self.attached_file = ""
        self.item = DATABASE.get_log(self.current_item_index)

    def on_file_drop(self, event):
        """Handles the drop of files."""
        self.attached_file = event.data
        print(f"File Dropped: {self.attached_file}")

        # You can add functionality to display the attachment or file here
        self.attach_area.config(text=f"File: {self.attached_file}")

    def on_save(self, *_):
        cat_id = self.dropdown2.current() + 1
        act_id = self.dropdown1.current() + 1
        desc = self.text_field.get("1.0", tk.END).strip()
        attach = self.attached_file or ""
        DATABASE.add_log(cat_id, act_id, desc, attach)
        self.refresh()


if __name__ == "__main__":
    app = App()
    app.mainloop()
