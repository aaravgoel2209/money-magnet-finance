import pandas as pd
import csv
from datetime import datetime
import matplotlib.pyplot as plt
from data_entry import get_amount, get_category, get_date, get_description
from colorama import Fore, Back, Style, init
import pyfiglet
import os

# Initialize colorama
init(autoreset=True)

class CSV:
    CSV_FILE = 'finance_data.csv'
    COLUMNS = ["date", "amount", "category", "description"]
    FORMAT = "%d-%m-%Y"
    
    @classmethod
    def initialize_csv(cls):
        try:
            pd.read_csv(cls.CSV_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns=cls.COLUMNS)
            df.to_csv(cls.CSV_FILE, index=False)

    @classmethod
    def add_entry(cls, date, amount, category, description):
        new_entry = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description
        }
        with open(cls.CSV_FILE, 'a', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=cls.COLUMNS)
            writer.writerow(new_entry)
            
        print(Fore.GREEN + "Entry added successfully.")
    
    @classmethod    
    def get_transactions(cls, start_date, end_date):
        df = pd.read_csv(cls.CSV_FILE)
        df["date"] = pd.to_datetime(df["date"], format=CSV.FORMAT)
        start_date = datetime.strptime(start_date, CSV.FORMAT)
        end_date = datetime.strptime(end_date, CSV.FORMAT)

        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask]

        if filtered_df.empty:
            print(Fore.RED + "No transactions found in the given date range.")
        else:
            print(
                f"Transactions from {start_date.strftime(CSV.FORMAT)} to {end_date.strftime(CSV.FORMAT)}"
            )
            print(
                filtered_df.to_string(
                    index=False, formatters={"date": lambda x: x.strftime(CSV.FORMAT)}
                )
            )

        return filtered_df

    @classmethod
    def get_total_balance(cls):
        df = pd.read_csv(cls.CSV_FILE)
        income = df[df['category'] == "Income"]['amount'].sum()
        expenses = df[df['category'] == "Expense"]['amount'].sum()
        return income - expenses

    @classmethod
    def export_to_csv(cls):
        df = pd.read_csv(cls.CSV_FILE)
        filename = input("Enter the filename to export to (e.g., 'transactions_backup.csv'): ")
        df.to_csv(filename, index=False)
        print(Fore.GREEN + f"Data exported to {filename} successfully!")

    @classmethod
    def search_transactions(cls, query):
        df = pd.read_csv(cls.CSV_FILE)
        df["date"] = pd.to_datetime(df["date"], format=CSV.FORMAT)
        filtered_df = df[df.apply(lambda row: query.lower() in row.to_string().lower(), axis=1)]
        
        if filtered_df.empty:
            print(Fore.RED + "No transactions found matching the search criteria.")
        else:
            print(Fore.CYAN + f"Search results for '{query}':")
            print(filtered_df.to_string(index=False, formatters={"date": lambda x: x.strftime(CSV.FORMAT)}))

    @classmethod
    def get_transaction_count(cls):
        df = pd.read_csv(cls.CSV_FILE)
        count_by_category = df['category'].value_counts()
        print(Fore.CYAN + "\nTransaction Count by Category:")
        print(count_by_category)

    @classmethod
    def categorize_expenses(cls, keywords, category):
        df = pd.read_csv(cls.CSV_FILE)
        for keyword in keywords:
            df.loc[df['description'].str.contains(keyword, case=False), 'category'] = category
        df.to_csv(cls.CSV_FILE, index=False)
        print(Fore.GREEN + f"Expenses categorized under '{category}'.")

    @classmethod
    def set_budget_limit(cls, category, limit):
        df = pd.read_csv(cls.CSV_FILE)
        category_expense = df[df['category'] == category]['amount'].sum()
        if category_expense > limit:
            print(Fore.RED + f"Warning: You have exceeded your {category} budget by ${category_expense - limit:.2f}")
        else:
            print(Fore.GREEN + f"You are within your {category} budget. Total spent: ${category_expense:.2f}")

    @classmethod
    def show_monthly_summary(cls):
        df = pd.read_csv(cls.CSV_FILE)
        df["date"] = pd.to_datetime(df["date"], format=CSV.FORMAT)
        current_month = datetime.now().month
        current_year = datetime.now().year
        monthly_data = df[(df['date'].dt.month == current_month) & (df['date'].dt.year == current_year)]
        
        total_income = monthly_data[monthly_data['category'] == 'Income']['amount'].sum()
        total_expense = monthly_data[monthly_data['category'] == 'Expense']['amount'].sum()
        net_savings = total_income - total_expense

        print(Fore.CYAN + f"Monthly Summary for {datetime.now().strftime('%B %Y')}:")
        print(f"Total Income: ${total_income:.2f}")
        print(f"Total Expense: ${total_expense:.2f}")
        print(f"Net Savings: ${net_savings:.2f}")

def add():
    CSV.initialize_csv()
    date = get_date("Enter the date of the transaction (dd-mm-yyyy) or enter for today's date: ", allow_default=True)
    amount = get_amount()
    category = get_category()
    description = get_description()
    CSV.add_entry(date, amount, category, description)

def show_total_balance():
    balance = CSV.get_total_balance()
    print(Fore.CYAN + f"Your current balance is: ${balance:.2f}")

def export_data():
    CSV.export_to_csv()

def search_transactions():
    query = input("Enter a keyword to search for (e.g., 'Rent', 'Salary'): ")
    CSV.search_transactions(query)

def set_budget():
    category = input("Enter the category you want to set a budget for: ")
    limit = float(input(f"Enter the budget limit for {category}: "))
    CSV.set_budget_limit(category, limit)

def categorize_expenses():
    keywords = input("Enter keywords to categorize (comma-separated): ").split(',')
    category = input("Enter the category you want to assign: ")
    CSV.categorize_expenses([keyword.strip() for keyword in keywords], category)

def show_monthly_summary():
    CSV.show_monthly_summary()

def main():
    print(Fore.YELLOW + Style.BRIGHT + pyfiglet.figlet_format("Finance Tracker"))
    print(Fore.CYAN + "Welcome to your personal finance tracker!")

    while True:
        print("\n" + Fore.GREEN + "1." + Style.BRIGHT + " Add a new transaction")
        print(Fore.GREEN + "2." + Style.BRIGHT + " View transactions and summary within a date range")
        print(Fore.GREEN + "3." + Style.BRIGHT + " View Total Balance")
        print(Fore.GREEN + "4." + Style.BRIGHT + " Export Data to CSV")
        print(Fore.GREEN + "5." + Style.BRIGHT + " Search Transactions")
        print(Fore.GREEN + "6." + Style.BRIGHT + " Set Budget Limit")
        print(Fore.GREEN + "7." + Style.BRIGHT + " Categorize Expenses")
        print(Fore.GREEN + "8." + Style.BRIGHT + " View Transaction Count by Category")
        print(Fore.GREEN + "9." + Style.BRIGHT + " Show Monthly Summary")
        print(Fore.GREEN + "10." + Style.BRIGHT + " Exit")
        
        choice = input(Fore.BLUE + "Enter your choice (1-10): ")

        if choice == "1":
            add()
        elif choice == "2":
            start_date = get_date("Enter the start date (dd-mm-yyyy): ")
            end_date = get_date("Enter the end date (dd-mm-yyyy): ")
            df = CSV.get_transactions(start_date, end_date)
        elif choice == "3":
            show_total_balance()
        elif choice == "4":
            export_data()
        elif choice == "5":
            search_transactions()
        elif choice == "6":
            set_budget()
        elif choice == "7":
            categorize_expenses()
        elif choice == "8":
            CSV.get_transaction_count()
        elif choice == "9":
            show_monthly_summary()
        elif choice == "10":
            print(Fore.RED + "Exiting..." + Style.BRIGHT)
            break
        else:
            print(Fore.RED + "Invalid choice. Enter 1-10.")

main()
