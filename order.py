import restaurant.py

class Order:
    def __init__(self, restaurant, items, total):
        self.restaurant = restaurant
        self.items = items
        self.total = total