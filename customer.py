import order as od
import billing as bl
import restaurant as rs

class Customer:
    '''
    This class contains the information for a customer. It holds the name as a string, the account as a Billing_Account object, and holds a current order and a list of past orders.
    '''
    def __init__(self, name, account):
        self.name = name
        self.account = bl.Billing_Account(account.number, account.balance)
        self.current_order = od.Order(rs.Restaurant("default_name"))
        self.order_history = []
    def changeName(self,new_name):
        self.name = new_name
    def changeAccount(self, new_account):
        self.account = new_account
    def newOrder(self,restaurant, items):
        self.current_order = od.Order(restaurant, items)
    def orderUp(self):
        '''
        Called when an order is complete. Pushes the current order into the order history list.
        '''
        self.order_history.append(self.current_order)
        self.account.remove_funds(self.current_order.total)
        self.current_order = od.Order(rs.Restaurant("default_name"))
    def __str__(self):
        return f'Customer: {self.name}, Account: {self.account}, Current Order: {self.current_order}, Order History: {self.order_history}'
    
