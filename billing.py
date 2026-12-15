class Billing_Account:
    '''
    Represents a billing account. Holds an account number and a balance.
    '''
    def __init__(self, number, balance):
        '''
        Constructor that takes a passed-in balance and account number.
        '''
        self.number = number
        self.balance = float(balance)
    def remove_funds(self, cost):
        self.balance -= cost
        '''
        Subtracts a number from the balance.
        '''
    def add_funds(self, gains):
        '''
        Adds a number to the balance.
        '''
        self.balance += gains
    def __str__(self):
        """
        Overloaded string operator that prints the account number and balance
        """
        return f"Account number is: {self.number} current balance is: ${self.balance:.2f}"
    
    def get_number(self):
        '''
        Returns the account number.
        '''
        return self.number
    
