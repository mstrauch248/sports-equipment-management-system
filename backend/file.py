import json
from pathlib import Path

data_file = Path("items.json")

def load_items():
    """Loads all devices from the JSON file."""
    if not data_file.exists():
        return {}

    with open(data_file, "r", encoding="utf-8") as file:
        return json.load(file)


def save_items(items):
    """Saves all devices to the JSON file."""
    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(items, file, indent=4, ensure_ascii=False)


def get_next_id(items):
    """Returns the next free device ID."""
    if not items:
        return "1"

    return str(max(int(item_id) for item_id in items.keys()) + 1)