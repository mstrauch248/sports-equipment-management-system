import tkinter as tk

from frontend.gui import SportEquipmentGUI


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