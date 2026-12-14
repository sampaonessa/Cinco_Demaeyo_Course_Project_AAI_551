"""
Tests file loading and saving functions
"""
import pandas as pd 
import pytest
import restaurant as rs
import runtime as run

def write(path, text):
    path.write_text(text)
    return path
#openCustomerCSV
@pytest.mark.parametrize("filename", ["does_not_exist.csv", "customers.cvs",""])
def test_open_customers_bad_file_name(tmp_path, monkeypatch, filename):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(FileNotFoundError):
        run.openCustomerCSV(filename)

def test_open_customers_folder_instead_of_file(tmp_path):
    with pytest.raises(OSError):
        run.openCustomerCSV(tmp_path)

def test_open_customers_empty_file(tmp_path):
    with pytest.raises(pd.errors.EmptyDataError):
        run.openCustomerCSV(write(tmp_path / "empty.csv", ""))

def test_open_customers_wrong_columns(tmp_path):
    bad = write(tmp_path/"bad.csv","Name,Balance\nJohn,300\n")
    with pytest.raises(ValueError, match="missing colums"):
        run.openCustomerCSV(bad)

def test_open_customers_bad_balance(tmp_path):
    bad = write(tmp_path / "bad.csv", "Name,Account Number,Account Balance\nJohn,123,lots\n")
    with pytest.raises(ValueError):
        run.openCustomerCSV(bad)
#save customerCSV
def test_save_customers_folder_instead_of_file(tmp_path):
    customers = run.newCustomer("Peter", pd.DataFrame(columns=['Customer']))
    with pytest.raises(OSError):
        run.saveCustomerCSV(customers, tmp_path)

def test_save_customers_missing_folder(tmp_path):
    customers = run.newCustomer("Peter", pd.DataFrame(columns=['Customer']))
    with pytest.raises(OSError):
        run.saveCustomerCSV(customers, tmp_path / "no_such_folder" / "out.csv")

def test_save_then_open_round_trip(tmp_path):
    customers = run.newCustomer("Peter", pd.DataFrame(columns=['Customer']), 800)
    run.saveCustomerCSV(customers, tmp_path / "out.csv")
    loaded = run.openCustomerCSV(tmp_path / "out.csv").loc[0, 'Customer']
    original = customers.loc[0, 'Customer']
    assert loaded.name == "Peter"
    assert loaded.account.balance == 800
    assert loaded.account.get_number() == original.account.get_number()
#openRestaurantCSVfolder
def test_open_restaurants_missing_folder(tmp_path):
    with pytest.raises(FileNotFoundError):
        run.openRestaurantCSVfolder(tmp_path / "no_such_folder")

def test_open_restaurants_file_instead_of_folder(tmp_path):
    menu = write(tmp_path / "menu.csv", "Item,Cost\nFries,1.99\n")
    with pytest.raises(NotADirectoryError):
        run.openRestaurantCSVfolder(menu)

def test_open_restaurants_empty_menu_file(tmp_path):
    write(tmp_path / "Empty.csv", "")
    with pytest.raises(pd.errors.EmptyDataError):
        run.openRestaurantCSVfolder(tmp_path)

def test_open_restaurants_wrong_columns(tmp_path):
    write(tmp_path / "Bad.csv", "Food,Price\nFries,1.99\n")
    with pytest.raises(ValueError, match="Item"):
        run.openRestaurantCSVfolder(tmp_path)

def test_open_restaurants_ignores_other_files(tmp_path):
    write(tmp_path / "notes.txt", "not a menu")
    write(tmp_path / "Diner.csv", "Item,Cost\nFries,1.99\n")
    restaurants = run.openRestaurantCSVfolder(tmp_path)
    assert [r.name for r in restaurants] == ["Diner"]
#Restaurant import menu
def test_import_menu_bad_file_name(tmp_path):
    with pytest.raises(FileNotFoundError):
        rs.Restaurant("Diner").import_menu(tmp_path / "does_not_exist.csv")