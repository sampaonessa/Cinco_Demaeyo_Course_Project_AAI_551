import Order.py

class Customer:
    '''
    This class contains the infomration for a customer. It holds the name as a string, the account as a Billing_Account object, and holds a current order and a list of past orders.
    '''
    def __init__(self, name, account):
        self.name = name
        self.account = account
        self.current_order = Order()
        self.order_history = []
    def changeName(self,new_name):
        self.name = new_name
    def changeAccount(self, new_account):
        self.account = new_account
    def newOrder(self,order):
        self.current_order = order
    def orderUp(self):
        '''
        Called when an order is complete. Pushes the current order into the order history list.
        '''
        self.order_history.append(self.current_order)
        self.current_order = Order()
    
