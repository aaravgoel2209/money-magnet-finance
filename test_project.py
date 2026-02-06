import pytest
import os
import pandas as pd
from project import CSV
from data_entry import get_amount, get_category, get_date, get_description

# Test case 1: Test adding a transaction entry
def test_add_entry():
    # Use a temporary file name for testing
    CSV.CSV_FILE = 'test_finance_data.csv'
    
    # Initialize the CSV file (creates an empty CSV if not already created)
    CSV.initialize_csv()
    
    # Add a transaction
    CSV.add_entry("01-01-2025", 1000.00, "Income", "Salary")
    
    # Read the CSV and check if the transaction was added
    df = pd.read_csv(CSV.CSV_FILE)
    assert len(df) == 1  # There should be exactly 1 transaction
    assert df.iloc[0]["amount"] == 1000.00  # Amount should be 1000.00
    assert df.iloc[0]["category"] == "Income"  # Category should be 'Income'

# Test case 2: Test calculating the total balance (income - expense)
def test_get_total_balance():
    CSV.CSV_FILE = 'test_finance_data.csv'
    
    # Initialize the CSV file and add some transactions
    CSV.initialize_csv()
    CSV.add_entry("01-01-2025", 1000.00, "Income", "Salary")
    CSV.add_entry("02-01-2025", 200.00, "Expense", "Rent")
    
    # Get total balance (1000 - 200)
    balance = CSV.get_total_balance()
    assert balance == 800.00  # Income - Expense = 800

# Test case 3: Test transaction count by category
def test_transaction_count():
    CSV.CSV_FILE = 'test_finance_data.csv'
    
    # Initialize the CSV file and add transactions
    CSV.initialize_csv()
    CSV.add_entry("01-01-2025", 1000.00, "Income", "Salary")
    CSV.add_entry("02-01-2025", 200.00, "Expense", "Rent")
    CSV.add_entry("03-01-2025", 150.00, "Expense", "Food")
    
    # Get transaction count by category
    df = pd.read_csv(CSV.CSV_FILE)
    category_counts = df['category'].value_counts()
    
    assert category_counts["Income"] == 1  # Expect 1 transaction in 'Income' category
    assert category_counts["Expense"] == 2  # Expect 2 transactions in 'Expense' category

    # Clean up: Delete the test CSV file after the test
    if os.path.exists(CSV.CSV_FILE):
        os.remove(CSV.CSV_FILE)
