"""
Simulates customers placing random orders at a set time interval, and logs every order to a csv file.
Run with: python simulation.py   (press Ctrl+C, or "Interrupt Kernel" in Jupyter, to stop it)

The logged orders can be used as extra training data for the order predictions in predict.py.
"""
import random
import time
import os
import pandas as pd
import fileIO as fio

def logOrder(customer, order, filename):
    '''
    Appends one completed order to a csv file, one row per order. The file and its header row are
    created the first time an order is logged. Items are joined with "|" because item names can
    contain commas. Items that are not on the menu are left out, and an order with no real items is skipped.
    '''
    # Order.calculate_total skips unknown items when adding up the total, so skip them here as well
    items = [item for item in order.items if item in order.restaurant.menu['Item'].values]
    if not items:
        return
    row = pd.DataFrame([{
        'Account Number': customer.account.get_number(),
        'Name': customer.name,
        'Restaurant': order.restaurant.name,
        'Items': '|'.join(items),
        'Total': round(float(order.total), 2)
    }])
    # Only write the column names if the file is new or empty, otherwise every row would repeat them
    new_file = not os.path.exists(filename) or os.path.getsize(filename) == 0
    row.to_csv(filename, mode='a', header=new_file, index=False)

def runSimulation(customers, restaurants, interval=2.0, max_orders=None, log_file="orders.csv"):
    '''
    The main loop. Every "interval" seconds a random customer orders random items from a random restaurant.
    It runs until max_orders orders have been placed, or until it is stopped with Ctrl+C if max_orders is None.
    Returns the number of orders placed. Raises ValueError if there are no customers or no restaurants.
    '''
    if len(customers) == 0 or len(restaurants) == 0:
        raise ValueError("The simulation needs at least one customer and one restaurant")

    count = 0
    try:
        while max_orders is None or count < max_orders:
            # Pick who is ordering, where from, and between 1 and 3 different menu items
            customer = random.choice(list(customers['Customer']))
            restaurant = random.choice(restaurants)
            menu_items = list(restaurant.menu['Item'])
            items = random.sample(menu_items, random.randint(1, min(3, len(menu_items))))

            # Use the same methods as the real program: newOrder makes the order, orderUp charges the account
            customer.newOrder(restaurant, items)
            order = customer.current_order

            # Refill accounts that run low so that the simulation never stops with an unpaid order
            while customer.account.balance < order.total:
                customer.account.add_funds(200)

            customer.orderUp()
            logOrder(customer, order, log_file)
            count += 1
            print(f"{customer.name} ordered {', '.join(items)} from {restaurant.name} (${order.total:.2f})")
            # Wait before the next order
            time.sleep(interval)
    except KeyboardInterrupt:
        # Ctrl+C is how the loop is meant to be stopped, so it is not treated as an error
        print("Simulation stopped.")
    return count

if __name__ == "__main__":
    # Only runs when this file is run directly, not when the tests import it.
    # Orders are placed in memory only, so customers.csv is left alone. Everything is recorded in orders.csv.
    customers = fio.openCustomerCSV("customers.csv")
    restaurants = fio.openRestaurantCSVfolder("menus")
    runSimulation(customers, restaurants, interval=2.0)
