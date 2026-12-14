class Billing_Account:
    '''
    Represents a billing account. Holds an account number and a balance.
    '''
    def __init__(self, number, balance):
        self.number = number
        self.balance = float(balance)
    def remove_funds(self, cost):
        self.balance -= cost
    def add_funds(self, gains):
        self.balance += gains
    def __str__(self):
        return "Account number is: " + str(self.number) + " current balance is: $" + str(self.balance)
    def get_number(self):
        return self.number
    
