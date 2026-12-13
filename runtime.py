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
    customers = pd.DataFrame()
    try:
        df = pd.read_csv(filename)
        for index, row in df.iterrows():
            account = bl.Billing_Account(row['Account Number'], row['Account Balance'])
            customer = cus.Customer(row['Name'], account)
            customers = customers.append(customer, ignore_index=True)
    except FileNotFoundError:
        print(f"File not found: {filename}")
    except pd.errors.EmptyDataError:
        print(f"File is empty: {filename}")
    return customers


def saveCustomerCSV(customers, filename):
    '''
    Saves a dataframe of Customer objects to a csv file.
    '''
    df = pd.DataFrame(columns=['Name', 'Account Number', 'Account Balance', 'Current Order', 'Order History'])
    for index, customer in customers.iterrows():
        df = df.append({'Name': customer.name, 'Account Number': customer.account.number, 'Account Balance': customer.account.balance, 'Current Order': customer.current_order, 'Order History': customer.order_history}, ignore_index=True)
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

