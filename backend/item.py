from pprint import pprint

class Item:
    def __init__(self, name, purchase_date, manufacturer, category):
        self.name = name
        self.purchase_date = purchase_date
        self.manufacturer = manufacturer
        self.category = category

    def to_item_dict(self):
        return {
            "name": self.name,
            "purchase_date": self.purchase_date,
            "manufacturer": self.manufacturer,
            "category": self.category
        }
