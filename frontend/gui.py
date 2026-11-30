import tkinter as tk
from tkinter import ttk, messagebox
from backend.item import Category

import requests

API_URL = "http://127.0.0.1:5000"

"""Static variables. These are terms, that are used in the whole GUI. They should only be changed here to avoid typing mistakes."""

ID = "ID"
NAME = "Name"
MANUFACTURER = "Manufacturer"
CATEGORY = "Category"
PURCHASE_DATE = "Purchase date"

class SportEquipmentGUI:
    """Graphical user interface for the sport equipment rental system."""

    def __init__(self, root):
        self.root = root
        self.root.title("Sports Equipment Management System")
        self.root.geometry("750x520")

        self.selected_item_id = None

        self.create_widgets()

    def create_widgets(self):
        """Creates all GUI widgets. """

        """A Treeview object, to show the items in tabular form. The metadata is also displayed here."""

        self.tree = ttk.Treeview(self.root,
                                 columns=(ID, NAME, MANUFACTURER, CATEGORY, PURCHASE_DATE),
                                 show="headings")

        self.tree.heading(ID, text=ID)
        self.tree.heading(NAME, text=NAME)
        self.tree.heading(MANUFACTURER, text=MANUFACTURER)
        self.tree.heading(CATEGORY, text=CATEGORY)
        self.tree.heading(PURCHASE_DATE, text=PURCHASE_DATE)

        self.tree.column(ID, width=50)
        self.tree.column(NAME, width=150)
        self.tree.column(PURCHASE_DATE, width=150)
        self.tree.column(CATEGORY, width=150)
        self.tree.column(MANUFACTURER, width=150)

        self.tree.pack(pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.show_selected_item)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=5)

        """Various buttons, entry fields and comboboxes. Entry fields are used for the search function.
        Comboboxes are implemented for categories to only display valid options."""

        tk.Button(
            button_frame,
            text="Load all items",
            command=self.load_all_items,
        ).grid(row=0, column=0, columnspan=2, pady=(0, 10))

        self.category_box = ttk.Combobox(
            button_frame,
            values=[c.value for c in Category]
        )
        self.category_box.grid(row=1, column=0, sticky="ew", padx=5)

        tk.Button(
            button_frame,
            text="Load category",
            command=self.load_by_category,
        ).grid(row=1, column=1, padx=5)

        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=5)

        self.search_entry = tk.Entry(search_frame, width=24)
        self.search_entry.grid(row=0, column=0, sticky="ew", padx=5)

        tk.Button(
            search_frame,
            text="Search name",
            command=self.search_by_name,
        ).grid(row=0, column=1, padx=5)

        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)

        form_frame.columnconfigure(1, weight=1)

        self.name_entry = self.create_labeled_entry(form_frame, NAME, 0)
        self.manufacturer_entry = self.create_labeled_entry(form_frame, MANUFACTURER, 1)

        tk.Label(form_frame, text=CATEGORY).grid(row=2, column=0, sticky="w")
        self.category_entry = ttk.Combobox(
            form_frame,
            values=[c.value for c in Category]
        )
        self.category_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=2)

        self.date_entry = self.create_labeled_entry(form_frame, PURCHASE_DATE, 3)

        action_frame = tk.Frame(self.root)
        action_frame.pack(pady=10)

        tk.Button(
            action_frame,
            text="Create item",
            command=self.create_item,
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            action_frame,
            text="Delete selected item",
            command=self.delete_item,
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            action_frame,
            text="Update selected item",
            command=self.update_item,
        ).grid(row=0, column=2, padx=5)

    def create_labeled_entry(self, parent, label, row):
        """Creates a label and an entry field."""

        tk.Label(parent, text=label).grid(row=row, column=0, sticky="w")
        entry = tk.Entry(parent, width=20)
        entry.grid(row=row, column=1, sticky="ew", padx=5, pady=2)
        return entry

    def display_items(self, items):
        """Displays items in the table."""

        self.selected_item_id = None
        self.tree.delete(*self.tree.get_children())

        for item_id, item in items.items():
            self.tree.insert("",
                             "end",
                             values=(item_id, item['name'], item['manufacturer'], item['category'],
                                     item['purchase_date']))

    def load_all_items(self):
        """Loads all items from the backend."""

        response = requests.get(f"{API_URL}/items")
        self.display_items(response.json())

    def load_by_category(self):
        """Loads all items of the selected category."""

        category = self.category_box.get()

        if not category:
            messagebox.showwarning("Input error", "Please select a category.")
            return

        response = requests.get(f"{API_URL}/items/category/{category}")
        self.display_items(response.json())

    def search_by_name(self):
        """Searches an item by exact name."""

        name = self.search_entry.get()

        response = requests.get(
            f"{API_URL}/items/search",
            params={"name": name},
        )

        self.display_items(response.json())

    def show_selected_item(self, event):
        """Displays metadata of the selected item in the entry fileds. The purpose is to show the current item in
        the entry fields. If I want to create a new item, I can use these as a template"""

        selection = self.tree.selection()
        if not selection:
            return

        tree_item_id = selection[0]
        item_data = self.tree.item(tree_item_id)

        self.selected_item_id = item_data["values"][0]

        response = requests.get(f"{API_URL}/items/{self.selected_item_id}")

        if response.status_code != 200:
            messagebox.showerror("Error", "Item could not be loaded.")
            return

        item = response.json()

        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, item["name"])

        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, item["purchase_date"])

        self.manufacturer_entry.delete(0, tk.END)
        self.manufacturer_entry.insert(0, item["manufacturer"])

        self.category_entry.set(item["category"])

    def create_item(self):
        """Creates a new item through the backend API."""

        new_item = {
            "name": self.name_entry.get(),
            "purchase_date": self.date_entry.get(),
            "manufacturer": self.manufacturer_entry.get(),
            "category": self.category_entry.get(),
        }

        response = requests.post(f"{API_URL}/items", json=new_item)

        if response.status_code == 201:
            messagebox.showinfo("Success", "Item was created.")
            self.load_all_items()
        else:
            messagebox.showerror(
                "Error",
                response.json().get("error", "Unknown error"),
            )

    def update_item(self):
        """Updates the selected item through the backend API."""

        if not self.tree.selection() or self.selected_item_id is None:
            messagebox.showwarning(
                "Input error",
                "Please select an item first."
            )
            return

        updated_item = {
            "name": self.name_entry.get(),
            "purchase_date": self.date_entry.get(),
            "manufacturer": self.manufacturer_entry.get(),
            "category": self.category_entry.get(),
        }

        response = requests.put(
            f"{API_URL}/items/{self.selected_item_id}",
            json=updated_item,
            timeout=5,
        )

        if response.status_code == 200:
            messagebox.showinfo("Success", "Item was updated.")
            self.load_all_items()
        else:
            messagebox.showerror(
                "Error",
                response.json().get("error", "Unknown error"),
            )

    def delete_item(self):
        """Deletes the selected item through the backend API."""

        if not self.selected_item_id:
            messagebox.showwarning("Input error", "Please select an item first.")
            return

        response = requests.delete(f"{API_URL}/items/{self.selected_item_id}")

        if response.status_code == 200:
            messagebox.showinfo("Success", "Item was deleted.")
            self.selected_item_id = None
            self.load_all_items()
        else:
            messagebox.showerror("Error", "Item could not be deleted.")


if __name__ == "__main__":
    root = tk.Tk()
    app = SportEquipmentGUI(root)
    root.mainloop()
