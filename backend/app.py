from flask import Flask, jsonify, request

from backend.database import db
from backend.item import Item

import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy.engine import URL

app = Flask(__name__)

load_dotenv(Path(__file__).resolve().parent / ".env")

app.config["SQLALCHEMY_DATABASE_URI"] = URL.create(
    drivername="postgresql+psycopg",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=int(os.environ["DB_PORT"]),
    database=os.environ["DB_NAME"]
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
        db.select(Item).where(Item.category == category)
    ).all()

    result = {
        str(item.id): item.to_dict()
        for item in items
    }

    return jsonify(result), 200


@app.route("/items/search", methods=["GET"])
def search_item_by_name():
    """Searches items by exact name."""

    name = request.args.get("name", "")

    items = db.session.scalars(
        db.select(Item).where(Item.name == name)
    ).all()

    results = {
        str(item.id): item.to_dict()
        for item in items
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


@app.route("/items/<int:item_id>", methods=["PUT"])
def update_item(item_id):
    """Updates an existing sports equipment item."""

    item = db.session.get(Item, item_id)

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Missing or invalid JSON data"}), 400

    required_fields = [
        "name",
        "purchase_date",
        "manufacturer",
        "category",
    ]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    updated_item = Item.from_dict(data)

    if not updated_item.is_valid():
        return jsonify({"error": "Invalid item data"}), 400

    item.name = updated_item.name
    item.purchase_date = updated_item.purchase_date
    item.manufacturer = updated_item.manufacturer
    item.category = updated_item.category

    db.session.commit()

    return jsonify(item.to_dict()), 200


@app.route("/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    """Deletes one selected item."""

    item = db.session.get(Item, item_id)

    if item is None:
        return jsonify({"error": "Item not found"}), 404

    deleted_item = item.to_dict()

    db.session.delete(item)
    db.session.commit()

    return jsonify({"deleted": deleted_item}), 200


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(host="0.0.0.0")
