import restaurant as rs
import customer as cus
import order as od
import billing as bl
import pandas as pd
import numpy as np
import pytest
import torch
import random
import os


def openCustomerCSV(filename):
    '''
    Opens a csv file of customers and returns a dataframe of Customer objects.
    '''
    customers = pd.DataFrame(columns=['Customer'])
    try:
        df = pd.read_csv(filename)
        for index, row in df.iterrows():
            account = bl.Billing_Account(row['Account Number'], row['Account Balance'])
            customer = cus.Customer(row['Name'], account)
            customer_df = pd.DataFrame({'Customer':[customer]})
            customers = pd.concat([customers, customer_df], ignore_index=True)
    except FileNotFoundError:
        print(f"File not found: {filename}")
    except pd.errors.EmptyDataError:
        print(f"File is empty: {filename}")
    return customers



def saveCustomerCSV(customers, filename):
    '''
    Saves a dataframe of Customer objects to a csv file.
    '''
    rows = []
    # Loop directly over the 'Customer' column to get the actual objects
    for customer in customers['Customer']:
        rows.append({
            'Name': customer.name,
            'Account Number': customer.account.get_number(),
            'Account Balance': customer.account.balance,
            'Current Order': customer.current_order,
            'Order History': customer.order_history
        })
        
    df = pd.DataFrame(rows, columns=['Name', 'Account Number', 'Account Balance', 'Current Order', 'Order History'])
    df.to_csv(filename, index=False)


def openRestaurantCSVfolder(file_path):
    restaurants  = []
    try:
        for filename in os.listdir(file_path):
            if filename.endswith(".csv"):
                restaurant_name = filename.split('/')[-1].split('.')[0]
                current_restaurant = rs.Restaurant(restaurant_name)
                current_restaurant.import_menu(os.path.join(file_path, filename))
            restaurants.append(current_restaurant)
    except FileNotFoundError:
        print(f"File not found: {filename}")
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
    try:
        for cust in current_customers['Customer']:
            if cust.name == name:
                return cust
        
        # If the loop finishes without returning, raise the error
        raise ValueError("Name not found!")
        
    except ValueError as e:
        print("Error!", e)
        return None



'''
customers = openCustomerCSV("customers.csv")

customers = newCustomer("Zane", customers, 300)

print(customers)

saveCustomerCSV(customers, "new_customers.csv")

'''