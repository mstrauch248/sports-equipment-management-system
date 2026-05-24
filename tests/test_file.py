from backend.file import get_next_id


def test_get_next_id_empty_dict():
    """Tests whether get_next_id function works properly, if the dictionary is empty."""

    items = {}

    assert get_next_id(items) == "1"


def test_get_next_id_existing_items():
    """Tests whether get_next_id function works properly, if there are already existing items."""

    items = {
        "1": {"name": "Bike"},
        "2": {"name": "Tent"},
    }

    assert get_next_id(items) == "3"
