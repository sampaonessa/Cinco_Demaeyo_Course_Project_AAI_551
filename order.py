import restaurant as rs

class Order:
    '''
    Represents an order. Contains the restaurant it was placed at, the items requested as a list of strings, and the total.
    '''
    def __init__(self, restaurant = "No restaurant set", items = []):
        self.restaurant = restaurant
        self.items = items
        self.calculate_total()

    def calculate_total(self):
        '''
        Calculates the total of the order based on the items and the restaurant's menu.
        '''
        self.total = 0
        for item in self.items:
            if item in self.restaurant.menu['Item'].values:
                item_cost = self.restaurant.menu.loc[self.restaurant.menu['Item'] == item, 'Cost'].values[0]
                self.total += item_cost
            else:
                print(f"Item '{item}' not found in {self.restaurant.name}'s menu.")
    
    def add_tip(self,tip_percentage):
        '''
        Adds a tip to the total based on a passed in percentage.
        '''
        self.total = self.total + (self.total*tip_percentage)
    def __str__(self):
        return f'Order from {self.restaurant} with items: {self.items} and total: ${self.total}'
    def __repr__(self):
        return f'Order from {self.restaurant} with items: {self.items} and total: ${self.total}'
    def __add__(self, other):
        '''
        Overloaded addition operator. Adds the total and the items of two orders together.
        '''
        if isinstance(other, Order):
            other.total = self.total + other.total
            other.items = self.items + other.items
            return other
        return NotImplemented