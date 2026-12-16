import restaurant as rs

class Order:
    '''
    Represents an order. Contains the restaurant it was placed at, the items requested as a list of strings, and the total.
    '''
    def __init__(self, restaurant, items = [], total = 0):
        '''
        Constructor that sets the restaurant, the items, and calculates the total.
        '''
        self.restaurant = restaurant
        self.items = items
        if total == 0:
            self.calculate_total()
        else:
            self.set_total(total)

    def calculate_total(self):
        '''
        Calculates the total of the order based on the items and the restaurant's menu.
        '''
        self.total = 0
        #For each item in the list, look up its corresponding value in the menu dataframe held by the restaurant object. Then add its value to the total.
        for item in self.items:
            if item in self.restaurant.menu['Item'].values:
                item_cost = self.restaurant.menu.loc[self.restaurant.menu['Item'] == item, 'Cost'].values[0]
                self.total += item_cost
            else:
                print(f"Item '{item}' not found in {self.restaurant.name}'s menu.")
                self.items.remove(item)

    
    '''
    Adds a tip to the total based on a passed in percentage. This is our use of lambda for the Part 2
    '''
    add_tip = lambda self, tip_percentage: setattr(self, 'total', self.total + (self.total * (tip_percentage/100)))

    def set_total(self, total):
        '''
        sets the total variable
        '''
        self.total = total

    def __str__(self):
        '''
        Overloaded str operator, returns the restaurant, items, and total as a string
        '''
        return f'Order from {self.restaurant} with items: {self.items} and total: ${self.total:.2f}'
    def __repr__(self):
        '''
        Overloaded repr operator, returns the restaurant, items, and total as a string. This is needed to print the list of orders in a customer's history
        '''
        return f'Order from {self.restaurant} with items: {self.items} and total: ${self.total:.2f}'
    def __add__(self, other):
        '''
        Overloaded addition operator. Adds the total and the items of two orders together.
        '''
        if isinstance(other, Order):
            other.total = self.total + other.total
            other.items = self.items + other.items
            return other
        return NotImplemented