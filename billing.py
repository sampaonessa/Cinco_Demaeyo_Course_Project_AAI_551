class Billing_Account:
    '''
    Represents a billing account. Holds an account number and a balance.
    '''
    def __init__(self, number, balance):
        '''
        Constructor that takes a passed-in balance and account number.
        '''
        self.number = str(number)
        self.balance = float(balance)
    def remove_funds(self, cost):
        '''
        Subtracts a number from the balance. Raises a ValueError if it goes below zero.
        '''
        try:
            if self.balance - cost > 0:
                self.balance -= cost
            else:
                raise ValueError("Balance cannot go below zero!")
        except ValueError as e:
            print(e)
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
    
