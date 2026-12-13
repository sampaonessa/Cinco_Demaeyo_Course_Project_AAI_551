import pandas as pd
class Restaurant:
    '''
    Represents a restaurant that can be ordered from. The name is a string, the menu is a dataFrame with 2 columns: item name and item price.
    '''
    def __init__(self, name):
        self.name = name
        blankmenu = {'Item':[],
                    'Cost':[]}
        self.menu = pd.DataFrame(blankmenu)
    def import_menu(self,menu):
        self.menu = menu
        