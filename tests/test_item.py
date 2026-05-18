from backend.item import Item


def test_item_to_dict():
    item = Item(
        name="Trekking Bike",
        purchase_date="2019-02-30",
        manufacturer="Scott",
        category="Bike",
    )

    result = item.to_dict()

    assert result["name"] == "Trekking Bike"
    assert result["category"] == "Bike"


def test_item_is_valid():
    item = Item(
        name="Kids Tent",
        purchase_date="2022-09-18",
        manufacturer="Kids Factory",
        category="Tent",
    )

    assert item.is_valid() is True
