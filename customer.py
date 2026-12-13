class Customer:
    def __init__(self, name, account):
        self.name = name
        self.account = account
        self.current_order = ""
        self.order_history = []
    def changeName(self,new_name):
        self.name = new_name
    
