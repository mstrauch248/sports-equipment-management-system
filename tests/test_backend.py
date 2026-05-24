from backend.app import app


def test_get_all_items_status_code():
    """Tests whether the GET route works properly."""

    client = app.test_client()

    response = client.get("/items")

    assert response.status_code == 200


def test_create_item_missing_fields():
    """Tests whether the POST route works properly."""

    client = app.test_client()

    response = client.post("/items", json={"name": "Test Item"})

    assert response.status_code == 400


def test_get_unknown_item():
    """Tests an unknown item ID in the GET route."""

    client = app.test_client()

    response = client.get("/items/9999")

    assert response.status_code == 404
