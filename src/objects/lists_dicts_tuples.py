class Inventory:
    def __init__(self):
        # Create an empty dictionary for the items.
        self.items = {}

    def add_item(self, name, quantity=1):
        # Add quantity to the item count.
        self.items[name] = self.items.get(name, 0) + quantity

    def remove_item(self, name, quantity=1):
        # Subtract quantity from the item count.
        # Raise ValueError (and change nothing) if quantity is more than the current count -
        # a missing item has count 0. When the count reaches 0, remove the item completely.
        current = self.items.get(name, 0)
        if current < quantity:
            raise ValueError
        new_current = current - quantity
        if new_current == 0 and name in self.items:
            del self.items[name]
        elif new_current > 0:
            self.items[name] = new_current

    def get_quantity(self, name):
        # Return zero if the item is missing.
        return self.items.get(name, 0)

    def get_items(self):
        # Return all items and their counts as a NEW dict (a copy) - changing it must not change the inventory.

        return self.items.copy()
