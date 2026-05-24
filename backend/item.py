from enum import Enum


class Category(Enum):
    """Valid Categories for a sports equipment item. These are the only possible options for a sports equipment item."""
    BIKE = "Bike"
    TENT = "Tent"
    KAYAK = "Kayak"


class Item:
    """Class for a rentable sports equipment item. It contains th attributes of an item."""

    def __init__(self, name, purchase_date, manufacturer, category):
        self.name = name
        self.purchase_date = purchase_date
        self.manufacturer = manufacturer
        self.category = category

    def to_dict(self):
        """Converts the item object into a dictionary for JSON storage."""

        return {
            "name": self.name,
            "purchase_date": self.purchase_date,
            "manufacturer": self.manufacturer,
            "category": self.category,
        }

    @classmethod
    def from_dict(cls, data):
        """Creates an item object from dictionary data."""

        return cls(
            name=data["name"],
            purchase_date=data["purchase_date"],
            manufacturer=data["manufacturer"],
            category=data["category"]
        )

    def is_valid(self):
        """Checks whether the item contains all required data. 'category' should only contain the possible options
        that are defined in Class Category."""

        return (
                self.name
                and self.purchase_date
                and self.manufacturer
                and self.category in [c.value for c in Category]
        )
