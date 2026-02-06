# MONEY MAGNET
#### Video Demo:  https://www.youtube.com/watch?v=fGktuT4OwAI
#### Description:
Welcome to the Finance Tracker project, a Python-based tool designed to help you manage your personal finances easily. The tool allows you to record transactions, view balances, set budgets, categorize expenses, and more. This README will guide you through the features and functionalities of the tool and how to use it.

## Features

The Finance Tracker offers several useful features to keep track of your finances:

1. **Transaction Entry**: You can add new transactions with details like date, amount, category (e.g., income or expense), and a description. This information is stored in a CSV file for easy access and management.

2. **View Transactions**: You can filter and view transactions within a specific date range. The transactions are displayed in a readable format, showing all relevant details such as date, amount, and category.

3. **Total Balance Calculation**: The tool calculates and displays the current balance by subtracting expenses from income. This gives you an overview of your financial situation.

4. **Export Data**: You can export your transactions to a CSV file for backup or further analysis. You just need to specify the filename, and the tool will take care of the rest.

5. **Search Transactions**: You can search for specific transactions using keywords. The tool will return any transactions that match the search query, making it easier to find specific expenses or incomes.

6. **Budget Limits**: You can set a budget limit for any category (e.g., "Food", "Entertainment"). The tool will notify you if you exceed your budget, helping you stay within your financial goals.

7. **Categorize Expenses**: The tool allows you to categorize expenses based on keywords in the description. You can assign specific categories to expenses to get a better view of your spending patterns.

8. **Monthly Summary**: At the end of each month, the tool provides a summary showing your total income, total expenses, and net savings. This feature helps you track your progress month by month.

## Usage

### Initialization

Before you start using the Finance Tracker, you need to initialize the CSV file where your transactions will be stored. The program will automatically create a `finance_data.csv` file if it doesn't exist already.

### Adding Transactions

To add a transaction, choose option **1** from the main menu. You'll be prompted to enter:

- **Date**: You can either enter the date manually or leave it blank to use the current date.
- **Amount**: Enter the amount for the transaction.
- **Category**: Select a category (e.g., Income, Expense).
- **Description**: Add a description for the transaction.

### Viewing Transactions and Balances

To view your transactions, choose option **2**. You will be asked to input a start and end date, and the program will display all transactions within that range.

To see your total balance, choose option **3**. The tool will show the difference between your total income and expenses.

### Budgeting and Categorization

You can set budget limits for categories by selecting option **6**. If you exceed the budget limit in any category, the program will alert you.

To categorize your expenses automatically, choose option **7**. You will be able to input keywords that will match certain descriptions in your transactions and categorize them accordingly.

### Data Export

If you need to backup your data or share it, you can export all transactions to a CSV file by choosing option **4**.

### Monthly Summary

You can see a summary of your finances for the current month by selecting option **9**. This will include your total income, total expenses, and net savings for the month.

## Setup Instructions

1. **Install Required Libraries**: This tool uses several Python libraries. You can install them using the following command:
   ```bash

   pip install pandas matplotlib pyfiglet colorama
