from backend.app import app


def test_get_all_items_status_code():
    client = app.test_client()

    response = client.get("/items")

    assert response.status_code == 200


def test_create_item_missing_fields():
    client = app.test_client()

    response = client.post("/items", json={"name": "Test Item"})

    assert response.status_code == 400


def test_get_unknown_item():
    client = app.test_client()

    response = client.get("/items/9999")

    assert response.status_code == 404
