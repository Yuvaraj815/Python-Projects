import json
from datetime import date
from pathlib import Path

TABLE_WIDTH = 76
DATA_FILE = Path(__file__).parent / "expenses.json"

def save_expenses(expenses):
    temp_file = DATA_FILE.with_suffix(".tmp")
    try:
        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)

        temp_file.replace(DATA_FILE)
        return True

    except (OSError, TypeError, ValueError) as e:
        print(f"Error saving expenses: {e}")
        return False

def validate_expenses(data):
    if not isinstance(data, list):
        return False

    for expense in data:
        if not isinstance(expense, dict):
            return False

        name = expense.get("name")
        if not isinstance(name, str) or not name.strip():
            return False

        amount = expense.get("amount")
        if type(amount) is not int or amount <= 0:
            return False

        category = expense.get("category")
        if not isinstance(category, str) or not category.strip():
            return False

        if "date" in expense:
            try:
                parsed_date = date.fromisoformat(expense["date"])
                if parsed_date.isoformat() != expense["date"]:
                    return False

            except (ValueError, TypeError):
                return False

    return True

def load_expenses():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not validate_expenses(data):
            print("Invalid expense data detected!")
            raise SystemExit(1)

        return data

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Invalid JSON file. Please check your expense data.")
        raise SystemExit(1)

    except PermissionError:
        print("Permission denied. Unable to read expense data.")
        raise SystemExit(1)

    except UnicodeDecodeError:
        print("Invalid file encoding!")
        raise SystemExit(1)

    except OSError as e:
        print(f"Unable to read expense file: {e}")
        raise SystemExit(1)

def add_expense(expenses):
    expense_name = input("Enter expense name: ").strip()
    if not expense_name:
        print("Expense name cannot be empty!")
        return

    try:
        expense_amount = int(input("Enter expense amount: ₹"))
    except ValueError:
        print("Invalid amount! Enter a whole number.")
        return

    if expense_amount > 0:
        expense_category = input("Enter expense category: ").strip()
        if not expense_category:
            print("Category cannot be empty!")
            return

        expense_date = date.today().isoformat()
        expenses.append({"name": expense_name, "amount": expense_amount, "category": expense_category, "date": expense_date})

        if save_expenses(expenses):
            print("Expense added successfully!")
        else:
            expenses.pop()
            print("Expense could not be saved. Please try again.")

    else:
        print("Invalid amount! Amount must be greater than zero.")

def calculate_total(expenses):
    total_expense = 0
    for expense in expenses:
        total_expense += expense["amount"]

    return total_expense

def view_expenses(expenses, title="All Expenses"):
    print(title.center(TABLE_WIDTH))
    if not expenses:
        print("No expenses found!")
    else:
        print(f"{'S.NO':<5} | {'Name':<15} | {'Amount':<12} | {'Category':<20} | {'Date':<10}")
        print("-" * TABLE_WIDTH)

        for index, expense in enumerate(expenses, start=1):
            expense_date = expense.get("date", "N/A")
            print(f"{index:<5} | {expense['name']:<15} | ₹{expense['amount']:<11} | {expense['category']:<20} | {expense_date:<10}")

        print("-" * TABLE_WIDTH)

def delete_expense(expenses):
    if not expenses:
        print("No expenses available to delete!")
        return

    view_expenses(expenses)

    try:
        expense_index = int(input("Enter the S.No of the expense to delete: "))
    except ValueError:
        print("Invalid input! Please enter a valid number.")
        return

    if 1 <= expense_index <= len(expenses):
        deleted_expense = expenses.pop(expense_index - 1)

        if save_expenses(expenses):
            print(f"{deleted_expense['name']} - ₹{deleted_expense['amount']} deleted successfully!")
        else:
            expenses.insert(expense_index - 1, deleted_expense)
            print("Deletion failed. Expense restored.")
    else:
        print("Invalid serial number! Please enter a valid number.")

def filter_expenses(expenses):
    if not expenses:
        print("No expenses available to filter!")
        return

    category = input("Enter the category: ").strip().lower()

    if not category:
        print("Please enter a category!")
        return

    filtered_expenses = [
        expense for expense in expenses
        if expense["category"].strip().lower() == category
    ]

    if not filtered_expenses:
        print("No matching expenses found!")
        return

    view_expenses(filtered_expenses, f"{category.title()} Expenses")

    print(f"Total Expenses in '{category.title()}' category: ₹{calculate_total(filtered_expenses)}")
    print(f"Total number of expenses in '{category.title()}' category: {len(filtered_expenses)}")

def monthly_report(expenses):
    if not expenses:
        print("No expenses available for monthly report!")
        return

    report_month = input("Enter the month (YYYY-MM): ").strip()

    try:
        if len(report_month) != 7:
            raise ValueError

        selected_month = date.fromisoformat(report_month + "-01")

        if selected_month.isoformat()[:7] != report_month:
            raise ValueError

    except ValueError:
        print("Invalid month! Use YYYY-MM format.")
        return

    monthly_expenses = [
        expense for expense in expenses
        if expense.get("date", "").startswith(report_month)
    ]

    if not monthly_expenses:
        print(f"No expenses found for {report_month}!")
        return

    view_expenses(monthly_expenses, f"{report_month} Expenses")

    monthly_total = calculate_total(monthly_expenses)
    total_transactions = len(monthly_expenses)
    average_expense = monthly_total / total_transactions

    highest_expense = max(
        monthly_expenses, key=lambda expense: expense["amount"]
    )

    lowest_expense = min(
        monthly_expenses, key=lambda expense: expense["amount"]
    )

    print(f"Total Transactions : {total_transactions}")
    print(f"Monthly Expenses   : ₹{monthly_total}")
    print(f"Average Expense    : ₹{average_expense:.2f}")
    print(f"Highest Expense    : {highest_expense['name']} - ₹{highest_expense['amount']}")
    print(f"Lowest Expense     : {lowest_expense['name']} - ₹{lowest_expense['amount']}")

    category_totals = {}

    for expense in monthly_expenses:
        category = expense["category"].strip().title()
        amount = expense["amount"]
        category_totals[category] = category_totals.get(category, 0) + amount

    print(" CATEGORY WISE EXPENSES ".center(TABLE_WIDTH, "-"))
    print(f"{'Category':<20} | {'Amount':<15} | {'Percentage':<15}")

    for category, amount in category_totals.items():
        percentage = (amount / monthly_total) * 100
        print(f"{category:<20} | ₹{amount:<14} | {percentage:.2f}%")

def main():
    expenses = load_expenses()

    while True:
        print("=" * TABLE_WIDTH)
        print("Personal Expense Tracker".center(TABLE_WIDTH))
        print("=" * TABLE_WIDTH)
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expenses")
        print("4. Delete Expense")
        print("5. Filter Expenses")
        print("6. Monthly Report")
        print("7. Exit")
        print("=" * TABLE_WIDTH)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_expense = calculate_total(expenses)
            print(f"Total Expenses: ₹{total_expense}")
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            filter_expenses(expenses)
        elif choice == "6":
            monthly_report(expenses)
        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice! Please select 1 to 7.")

if __name__ == "__main__":
    main()