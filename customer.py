import order as od
import billing as bl
import restaurant as rs

class Customer:
    '''
    This class contains the information for a customer. It holds the name as a string, the account as a Billing_Account object, and holds a current order and a list of past orders.
    '''
    def __init__(self, name, account):
        '''
        Constructor, uses the passed in name string as the name and the passed in account as the account, makes a blank order for the current order and an empty list for the order history.
        '''
        self.name = name
        self.account = bl.Billing_Account(account.number, account.balance)
        self.current_order = od.Order(rs.Restaurant("default_name"))
        self.order_history = []
    def changeName(self,new_name):
        '''
        changes the current name string.
        '''
        self.name = new_name
    def changeAccount(self, new_account):
        '''
        Uses the passed-in account as the customer's account member
        '''
        self.account = new_account
    def newOrder(self,restaurant, items):
        '''
        Uses the Order() constructor to set the member Order variable to a new Order object with the requested restaurant object and list of items.
        '''
        self.current_order = od.Order(restaurant, items)
    def orderUp(self):
        '''
        Called when an order is complete. Pushes the current order into the order history list, and sets the current order to a placeholder order.
        '''
        self.order_history.append(self.current_order)
        self.account.remove_funds(self.current_order.total)
        self.current_order = od.Order(rs.Restaurant("default_name"))
    def __str__(self):
        '''
        Overloaded string operator, prints the name, account number, balance, current order, and order history.
        '''
        return f'Customer: {self.name}, Account: {self.account}, Current Order: {self.current_order}, Order History: {self.order_history}'
    
