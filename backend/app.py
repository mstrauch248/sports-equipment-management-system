from flask import Flask, jsonify, request

from backend.item import Item
from backend.file import load_items, save_items, get_next_id

app = Flask(__name__)


@app.route("/items", methods=["GET"])
def get_all_items():
    """Returns all available items."""

    items = load_items()
    return jsonify(items), 200


@app.route("/items/category/<category>", methods=["GET"])
def get_items_by_category(category):
    """Returns all items of a selected category."""

    items = load_items()

    items_by_category = {
        item_id: item for item_id, item in items.items()
        if item["category"].lower() == category.lower()
    }

    return jsonify(items_by_category), 200


@app.route("/items/search", methods=["GET"])
def search_item_by_name():
    """Searches items by exact name."""

    name = request.args.get("name", "")
    items = load_items()

    results = {
        item_id: item
        for item_id, item in items.items()
        if item["name"] == name
    }

    return jsonify(results), 200


@app.route("/items/<item_id>", methods=["GET"])
def get_item_metadata(item_id):
    """Returns metadata of one selected item. If the item ID doesn't exist, it returns an error."""

    items = load_items()

    if item_id not in items:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(items[item_id]), 200


@app.route("/items", methods=["POST"])
def create_item():
    """Creates a new item. It uses the functions that were created in item.py."""

    data = request.get_json()

    if not data:
        return jsonify({"error": "Missing JSON data"}), 400

    required_fields = ["name", "purchase_date", "manufacturer", "category"]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    item = Item.from_dict(data)

    if not item.is_valid():
        return jsonify({"error": "Invalid device data"}), 400

    items = load_items()
    new_id = get_next_id(items)
    items[new_id] = item.to_dict()

    save_items(items)

    return jsonify({"id": new_id, "item": items[new_id]}), 201


@app.route("/items/<item_id>", methods=["DELETE"])
def delete_item(item_id):
    """Deletes one selected item."""

    items = load_items()

    if item_id not in items:
        return jsonify({"error": "Item not found"}), 404

    deleted_item = items.pop(item_id)
    save_items(items)

    return jsonify({"deleted": deleted_item}), 200


if __name__ == "__main__":
    app.run(debug=True)
