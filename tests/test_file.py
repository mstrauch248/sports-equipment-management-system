from backend.file import get_next_id


def test_get_next_id_empty_dict():
    items = {}

    assert get_next_id(items) == "1"


def test_get_next_id_existing_items():
    items = {
        "1": {"name": "Bike"},
        "2": {"name": "Tent"},
    }

    assert get_next_id(items) == "3"
