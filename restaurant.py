import pandas as pd
class Restaurant:
    '''
    Represents a restaurant that can be ordered from. The name is a string, the menu is a dataFrame with 2 columns: item name and item price.
    '''
    def __init__(self, name):
        '''
        Constructor that takes a name as a string. The menu is set as an empty dataframe with the correct columns, use import_menu to set the menu from a CSV.
        '''
        self.name = name
        #Make blank menu dict to convert to DataFrame with correct columns
        blankmenu = {'Item':[],
                    'Cost':[]}
        self.menu = pd.DataFrame(blankmenu)
    def import_menu(self,filename):
        '''
        Imports a menu from a csv file. The csv file must have 2 columns: item name and item price.
        '''
        try:
            self.menu = pd.read_csv(filename)
            #Checks to make sure the menu is in the expected format. If it is not, we raise an error.
            if "Item" and "Cost" not in self.menu.columns:
                raise ValueError(f"Missing 'Item' or 'Cost' column. Found: {self.menu.columns.tolist()}")
        except FileNotFoundError as e:
            print(f"File not found: {filename}")
            raise e
        except pd.errors.EmptyDataError as e:
            print(f"File is empty: {filename}")
            raise e
        except ValueError as e:
            print(e)
            raise e
    def add_item(self, item_name, item_price):
        '''
        Adds an item to the menu. The item name is a string, the item price is a float.
        '''
        new_item = pd.DataFrame({'Item':[item_name],'Cost':[item_price]})
        self.menu = pd.concat([self.menu,new_item],ignore_index=True)
    def __str__(self):
        '''
        Overloaded string operator, I opted to not print the menu here to save space. You can use print_menu() to print the menu.
        '''
        return f'Restaurant: {self.name}'
    def print_menu(self):
        '''
        Prints the menu of the restaurant. The menu is a dataFrame with 2 columns: item name and item price.
        '''
        print(f'Menu for {self.name}:')
        print(self.menu)
        