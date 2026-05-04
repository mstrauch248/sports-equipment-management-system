from pprint import pprint

inventar ={}
next_id = 1

class Item:
    def __init__(self, name, purchase_date, manufacturer, category):
        self.name = name
        self.purchase_date = purchase_date
        self.manufacturer = manufacturer
        self.category = category

    def add_item(self):
        global next_id
        inventar[next_id] =  {
                                        "name": self.name,
                                        "purchase_date": self.purchase_date,
                                        "manufacturer": self.manufacturer,
                                        "category": self.category
                                        }


        print(f"Gerät '{self.name}' mit ID {next_id} hinzugefügt.")
        next_id += 1




my_item = Item("Ketterer", "27.05.19", "Scott", "Fahrrad")
my_item2 = Item("Schaefer", "01.06.22", "Schneider", "Zelt")
my_item.add_item()
my_item2.add_item()
pprint(inventar)
