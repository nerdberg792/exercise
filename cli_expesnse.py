import os 
import json 
from datetime import datetime

DATA_FILE = "expenses.json"

def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense(amount, description, category):
    expenses = load_expenses()
    expenses.append({"amount": amount, "description": description, "category": category, "date": datetime.now().isoformat()})
    save_expenses(expenses)
    print(f"Expense added: {description} - {amount} - {category}")

def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return
    print("\nExpense Tracker")
    print("-" * 30)
    for expense in expenses:
        print(f"{expense['date']} - {expense['description']} - {expense['amount']} - {expense['category']}")

def monthly_report():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return
    print("\nMonthly Report")
    print("-" * 30)
    for expense in expenses:
        print(f"{expense['date']} - {expense['description']} - {expense['amount']} - {expense['category']}")

def main():
    while True:
        print("\nExpense Tracker")
        print("-" * 30)
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Report")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            amount = float(input("Enter the amount: "))
            description = input("Enter the description: ")
            category = input("Enter the category: ")
            add_expense(amount, description, category)
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_report()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()