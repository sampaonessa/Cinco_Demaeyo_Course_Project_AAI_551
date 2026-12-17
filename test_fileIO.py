"""
Tests file loading and saving functions
"""
import pandas as pd 
import pytest
import restaurant as rs
import fileIO as run

def write(path, text):
    """
    helper, allows for other test to more easly build csvs
    """
    path.write_text(text)
    return path
#openCustomerCSV
@pytest.mark.parametrize("filename", ["does_not_exist.csv", "customers.cvs",""])
def test_open_customers_bad_file_name(tmp_path, monkeypatch, filename):
    """
    raises an error when a filename is incorrect
    """
    monkeypatch.chdir(tmp_path) #moves test into temp empty folder
    with pytest.raises(FileNotFoundError):
        run.openCustomerCSV(filename)

def test_open_customers_folder_instead_of_file(tmp_path):
    """
    raises an error when a folder is passed instead of a file
    """
    with pytest.raises(OSError):
        run.openCustomerCSV(tmp_path)

def test_open_customers_empty_file(tmp_path):
    """
    an empty file raises an error
    """
    with pytest.raises(pd.errors.EmptyDataError):
        run.openCustomerCSV(write(tmp_path / "empty.csv", ""))

def test_open_customers_wrong_columns(tmp_path):
    """
    Raises an error when a file is missing a column
    """
    bad = write(tmp_path/"bad.csv","Name,Balance\nJohn,300\n")
    with pytest.raises(ValueError, match="missing columns"):
        run.openCustomerCSV(bad)

def test_open_customers_bad_balance(tmp_path):
    """
    raises an error when the balace is not a number
    """
    bad = write(tmp_path / "bad.csv", "Name,Account Number,Account Balance\nJohn,123,lots\n")
    with pytest.raises(ValueError):
        run.openCustomerCSV(bad)
#save customerCSV
def test_save_customers_folder_instead_of_file(tmp_path):
    """
    saving a o folder instead of a file name raises an error
    """
    customers = run.newCustomer("Peter", pd.DataFrame(columns=['Customer'])) #adds a customer to empty table, and return it
    with pytest.raises(OSError):
        run.saveCustomerCSV(customers, tmp_path)

def test_save_customers_missing_folder(tmp_path):
    """
    saving to folder that does not exist raises an error
    """
    customers = run.newCustomer("Peter", pd.DataFrame(columns=['Customer']))
    with pytest.raises(OSError):
        run.saveCustomerCSV(customers, tmp_path / "no_such_folder" / "out.csv")

def test_save_then_open_round_trip(tmp_path):
    """
    when a customer is saved and loaded again it should keep all the same information
    """
    customers = run.newCustomer("Peter", pd.DataFrame(columns=['Customer']), 800)
    run.saveCustomerCSV(customers, tmp_path / "out.csv") #gets customer from first row of table
    loaded = run.openCustomerCSV(tmp_path / "out.csv").loc[0, 'Customer']
    original = customers.loc[0, 'Customer']
    assert loaded.name == "Peter"
    assert loaded.account.balance == 800
    assert loaded.account.get_number() == original.account.get_number()
#openRestaurantCSVfolder
def test_open_restaurants_missing_folder(tmp_path):
    """
    a menu folder that does not exist raises an error
    """
    with pytest.raises(FileNotFoundError):
        run.openRestaurantCSVfolder(tmp_path / "no_such_folder")

def test_open_restaurants_file_instead_of_folder(tmp_path):
    """
    passing a file instead of a folder raises an error
    """
    menu = write(tmp_path / "menu.csv", "Item,Cost\nFries,1.99\n")
    with pytest.raises(NotADirectoryError):
        run.openRestaurantCSVfolder(menu)

def test_open_restaurants_empty_menu_file(tmp_path):
    """
    an empty menu csv raises an error
    """
    write(tmp_path / "Empty.csv", "")
    with pytest.raises(pd.errors.EmptyDataError):
        run.openRestaurantCSVfolder(tmp_path)

def test_open_restaurants_wrong_columns(tmp_path):
    """
    a menu csv with incorrect column names raises an error
    """
    write(tmp_path / "Bad.csv", "Food,Price\nFries,1.99\n")
    with pytest.raises(ValueError, match="Item"):
        run.openRestaurantCSVfolder(tmp_path)

def test_open_restaurants_ignores_other_files(tmp_path):
    """
    only .csv files are menus and .txt files should be skipped
    """
    write(tmp_path / "notes.txt", "not a menu")
    write(tmp_path / "Diner.csv", "Item,Cost\nFries,1.99\n")
    restaurants = run.openRestaurantCSVfolder(tmp_path)
    assert [r.name for r in restaurants] == ["Diner"]
#Restaurant import menu
def test_import_menu_bad_file_name(tmp_path):
    with pytest.raises(FileNotFoundError):
        rs.Restaurant("Diner").import_menu(tmp_path / "does_not_exist.csv")
