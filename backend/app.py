from flask import Flask, jsonify, request

from backend.file import load_items, save_items, get_next_id
from backend.database import db
from backend.item import Item

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "postgresql://postgres:REMOVED_PASSWORD@localhost:5432/sportsequipment_db"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/items", methods=["GET"])
def get_all_items():
    """Loads all stored items from PostgreSQL and returns them as JSON."""

    items = db.session.scalars(db.select(Item)).all()

    result = {
        str(item.id): item.to_dict()
        for item in items
    }

    return jsonify(result), 200


@app.route("/items/category/<category>", methods=["GET"])
def get_items_by_category(category):
    """Returns all items of a selected category."""

    items = db.session.scalars(
        db.select(Item).where(Item.category == category)).all()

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


@app.route("/items/<int:item_id>", methods=["GET"])
def get_item_metadata(item_id):
    """Returns metadata of one selected item. If the item ID doesn't exist, it returns an error."""

    item = db.session.get(Item, item_id)

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(item.to_dict()), 200



@app.route("/items", methods=["POST"])
def create_item():
    """Validates the received item data and stores a new item in PostgreSQL."""

    data = request.get_json()

    if not data:
        return jsonify({"error": "Missing JSON data"}), 400

    required_fields = [
        "name",
        "purchase_date",
        "manufacturer",
        "category",
    ]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    item = Item.from_dict(data)

    if not item.is_valid():
        return jsonify({"error": "Invalid item data"}), 400

    db.session.add(item)
    db.session.commit()

    return jsonify({
        "id": item.id,
        "item": item.to_dict(),
    }), 201


@app.route("/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    """Deletes one selected item."""

    items = load_items()

    if item_id not in items:
        return jsonify({"error": "Item not found"}), 404

    deleted_item = items.pop(item_id)
    save_items(items)

    return jsonify({"deleted": deleted_item}), 200

with app.app_context():
    db.create_all()

with app.app_context():

    bike = Item(
        name="Mountain Bike",
        purchase_date="2024-01-01",
        manufacturer="Cube",
        category="Bike"
    )

    db.session.add(bike)
    db.session.commit()


if __name__ == "__main__":
    app.run(debug=True)
