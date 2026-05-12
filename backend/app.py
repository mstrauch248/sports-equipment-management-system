from flask import Flask, jsonify
from backend.file import load_items

app = Flask(__name__)

@app.route("/items", methods=["GET"])
def get_all_items():
    items = load_items()
    return jsonify(items), 200

@app.route("/devices/category/<category>", methods=["GET"])
def get_items_by_category(category):

    devices = load_devices()

    filtered_devices = {
        device_id: device
        for device_id, device in devices.items()
        if device["category"].lower() == category.lower()
    }

    return jsonify(filtered_devices), 200

app.run()