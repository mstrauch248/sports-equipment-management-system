from enum import Enum

class Category(Enum):
    BIKE = "Bike"
    TENT = "Tent"
    KAYAK = "Kayak"

class Item:

    def __init__(self, name, purchase_date, manufacturer, category):
        self.name = name
        self.purchase_date = purchase_date
        self.manufacturer = manufacturer
        self.category = category

    def to_dict(self):
        return {
            "name": self.name,
            "purchase_date": self.purchase_date,
            "manufacturer": self.manufacturer,
            "category": self.category,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            name = data["name"],
            purchase_date = data["purchase_date"],
            manufacturer = data["manufacturer"],
            category = data["category"]
        )

    def is_valid(self):
        return (
                self.name
                and self.purchase_date
                and self.manufacturer
                and self.category in [c.value for c in Category]
        )
