import tkinter as tk

from frontend.gui import SportEquipmentGUI
"""Tests whether the table from the GUI exists and if the correct terms are used."""

def test_table_exists():
    root = tk.Tk()

    app = SportEquipmentGUI(root)

    columns = app.tree["columns"]

    assert "ID" in columns
    assert "Name" in columns
    assert "Manufacturer" in columns
    assert "Category" in columns
    assert "Purchase date" in columns

    root.destroy()