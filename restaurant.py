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
    def import_menu(self,filename):
        '''
        Imports a menu from a csv file. The csv file must have 2 columns: item name and item price.
        '''
        menu = pd.read_csv(filename)
        self.menu = menu
    def __str__(self):
        return f'Restaurant: {self.name}'
    def print_menu(self):
        print(f'Menu for {self.name}:')
        print(self.menu)
        