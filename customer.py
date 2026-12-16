import order as od
import billing as bl
import restaurant as rs
import re
import ast

class Customer:
    '''
    This class contains the information for a customer. It holds the name as a string, the account as a Billing_Account object, and holds a current order and a list of past orders.
    '''
    def __init__(self, name, account, order_history = []):
        '''
        Constructor, uses the passed in name string as the name and the passed in account as the account, makes a blank order for the current order and an empty list for the order history.
        '''
        self.name = name
        self.account = bl.Billing_Account(account.number, account.balance)
        self.current_order = od.Order(rs.Restaurant("default_name"))
        self.order_history = self.import_order_history(order_history)
    def changeName(self,new_name):
        '''
        Changes the current name string.
        '''
        self.name = new_name
    def changeAccount(self, new_account):
        '''
        Uses the passed-in account as the customer's account member.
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
    def import_order_history(self,order_history):
        '''
        Turns the order history list as read from the CSV back into a list of order objects.
        '''
        new_order_history = []
        #If the order history is blank, return an empty list
        if order_history == [''] or order_history == [] or order_history == [""]:
            return []
        
        for o in order_history:
            #Searches the string holding each order for its components: restaurant, items, and total. Makes a new order object with the data from the string and appends it to the new order history, then returns the new order history.
            pattern = r"Restaurant: (.*?) with items: (\[.*?\]) and total: \$(\d+\.\d{2})"
            match = re.search(pattern, o)
            if match:
                restaurant_str = match.group(1)
                restaurant = rs.Restaurant(restaurant_str)
                items = ast.literal_eval(
                    match.group(2)
                )  
                total = float(match.group(3))  # Converts "0.99" into a float
                new_order = od.Order(restaurant,items, total)
            
                new_order_history.append(new_order)
        return new_order_history

    
