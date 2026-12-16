'''
Tests for the order simulation in runtime.py.
'''
import pandas as pd
import pytest
import fileIO as fio 
import simulation as sim 

def test_simulation_places_and_logs_orders(tmp_path): #runs 10 order with no waiting, then checks if log file and customer history match
    customers = fio.newCustomer("Peter", pd.DataFrame(columns=['Customer']), 5)
    restaurants = fio.openRestaurantCSVfolder("menus")
    log = tmp_path / "orders.csv"
    assert sim.runSimulation(customers, restaurants, interval=0, max_orders=10, log_file=log) == 10
    orders = pd.read_csv(log)
    peter = customers.loc[0, 'Customer']
    assert len(orders) == 10
    assert len(peter.order_history) == 10
    assert peter.account.balance >= 0
# an empty list will raise an error
def test_simulation_needs_customers(tmp_path):
    with pytest.raises(ValueError):
        sim.runSimulation(pd.DataFrame(columns=['Customer']), [], max_orders=1)
