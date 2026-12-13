import restaurant.py

class Order:
    '''
    Represents an order. Contains the restaurant it was placed at, theitems requested, and the total.
    '''
    def __init__(self, restaurant, items, total):
        self.restaurant = restaurant
        self.items = items
        self.total = total
    def add_tip(self,tip_percentage):
        '''
        Adds a tip to the total based on a passed in percentage.
        '''
        self.total = self.total + (self.total*tip_percentage)
    