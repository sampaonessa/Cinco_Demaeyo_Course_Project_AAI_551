import restaurant as rs
import customer as cus
import order as od
import billing as bl
import pandas as pd
import numpy as np
import random
import os


def openCustomerCSV(filename):
    '''
    Opens a csv file of customers and returns a dataframe of Customer objects.
    '''
    #makes an empty dataframe to store customer objects in
    customers = pd.DataFrame(columns=['Customer'])
    try:
        #Read the CSV
        df = pd.read_csv(filename)
        for index, row in df.iterrows():
            #Instantiate an account, pass it to the customer constructor, then add it to the Dataframe by adding it to an empty dataframe and concatenating the new dataframe to the one declared outside the loop.
            account = bl.Billing_Account(row['Account Number'], row['Account Balance'])
            #Processes the column holding the order history so it can be properly imported into the new Customer object.
            order_history_str = row['Order History']
            order_history_str = order_history_str.strip("[]'")
            order_history_list = [item.strip() for item in order_history_str.split(",")]
            customer = cus.Customer(row['Name'], account,order_history_list)
            customer_df = pd.DataFrame({'Customer':[customer]})
            customers = pd.concat([customers, customer_df], ignore_index=True)
    #None is returned if the file does not open correctly
    except FileNotFoundError as e:
        print(f"File not found: {filename}")
        raise e
    except KeyError as e:
        print("customers file is not formatted correctly!")
        raise ValueError("customer CSV file is missing columns")
    except pd.errors.EmptyDataError as e:
        print(f"File is empty: {filename}")
        raise e
    #If no errors getting the file, the dataframe is returned.
    return customers



def saveCustomerCSV(customers, filename):
    '''
    Saves a dataframe of Customer objects to a csv file.
    '''
    try:
        #starts with an empty list.
        rows = []
        # Loop directly over the 'Customer' column to get the actual objects and save them as plaintext as a list of dicts.
        for customer in customers['Customer']:
            rows.append({
                'Name': customer.name,
                'Account Number': customer.account.get_number(),
                'Account Balance': customer.account.balance,
                'Current Order': customer.current_order,
                'Order History': customer.order_history
            })
        #Finally, the list of dicts is converted to a dataframe and written to the CSV.
        df = pd.DataFrame(rows, columns=['Name', 'Account Number', 'Account Balance', 'Current Order', 'Order History'])
        df.to_csv(filename, index=False)
    except (PermissionError, FileNotFoundError, IsADirectoryError) as e:
        print(f"Error saving customer file: {e}")
        raise e


def openRestaurantCSVfolder(file_path):
    '''
    Opens a folder of CSV files containing restaurant menus. The menus are returned as a list of Restaurant objects, the file name for each CSV is the restaurant name, and the menu is imported as a DataFrame.
    '''
    restaurants  = []
    try:
        for filename in os.listdir(file_path):
            #For every CSV file, make a Restaurant with the file name as the name and the menu as a dataframe imported from the CSV file.
            if filename.endswith(".csv"):
                restaurant_name = filename.split('/')[-1].split('.')[0]
                current_restaurant = rs.Restaurant(restaurant_name)
                current_restaurant.import_menu(os.path.join(file_path, filename))
                restaurants.append(current_restaurant)
    except FileNotFoundError as e:
        print(f"File not found: {file_path}")
        raise e
    except pd.errors.EmptyDataError as e:
        print(f"File is empty: {file_path}")
        raise e
    #Finally, return the restaurants list.
    return restaurants


def newCustomer(name, current_customers, account_balance=20):
    '''
    Creates and returns a new customer. The name and account balance are passed in, and the account number is randomly generated. The number is checked against the current customers to ensure it is unique. The customer is then added to the dataframe of current customers and the dataframe is returned.
    '''
    # Get the existing account numbers to ensure uniqueness
    existing_numbers = {
        cust.account.get_number() for cust in current_customers['Customer']
    }
    
    # Keep generating until we get a truly unique number
    new_account_number = str(random.randint(1000000000000000, 9999999999999999))
    while new_account_number in existing_numbers:
        new_account_number = str(random.randint(1000000000000000, 9999999999999999))

    #Look for the reqyested name and make sure it is not already taken. If it is, raise a ValueError and return None, else move along.
    try:
        existing_name = {
            cust.name for cust in current_customers['Customer']
        }
        if name in existing_name:
            raise ValueError("A customer with this name already exists! Returning to main menu...")
    except ValueError as e:
        print("Error! ",e)
        #print(current_customers)
        return None

    
    # Create the customer and append as a new row
    new_customer = cus.Customer(name, bl.Billing_Account(new_account_number, account_balance))
    new_row = pd.DataFrame({'Customer': [new_customer]})
    current_customers = pd.concat([current_customers, new_row], ignore_index=True)
    
    # Return the updated DataFrame
    return current_customers


def returningCustomer(name, current_customers):
    '''
    Searches for a customer in the dataframe and returns the customer with the passed in name.
    '''    
    try:
        #Iterate over all the customers in the Dataframe, return the one with the right name
        for cust in current_customers['Customer']:
            if cust.name == name:
                return cust
        
        # If the loop finishes without returning, raise the error and return None
        raise ValueError("Name not found!")
        
    except ValueError as e:
        print("Error!", e)
        return None

