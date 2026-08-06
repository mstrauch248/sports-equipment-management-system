from enum import Enum
from backend.database import db

class Category(Enum):
    """Valid Categories for a sports equipment item. These are the only possible options for a sports equipment item."""
    BIKE = "Bike"
    TENT = "Tent"
    KAYAK = "Kayak"


class Item(db.Model):
    """Class for a rentable sports equipment item. It contains the attributes of an item."""

    __tablename__ = "item"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    purchase_date = db.Column(db.String(20), nullable=False)
    manufacturer = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)

    def __init__(self, name, purchase_date, manufacturer, category, id=None):
        self.id = id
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
