class ShoppingList:
    def __init__(self):
        self.items = {}

    def add(self, item, qty):
        self.items[item] = self.items.get(item, 0) + qty

    def remove(self, item):
        if item in self.items:
            del self.items[item]
            return True
        return False

    def show(self):
        for i, (item, qty) in enumerate(self.items.items(), start=1):
            print(i, f"{item}: {qty}")

    def clear(self):
        self.items.clear()

    def count(self):
        return len(self.items)
# it needs loop to run!