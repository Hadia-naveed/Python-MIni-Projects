import csv
from datetime import datetime

FILENAME = 'expenses.csv'

# Load expenses from CSV file
def load_expenses():
    expenses = []
    try:
        with open(FILENAME, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['amount'] = float(row['amount'])  # Convert amount to float
                expenses.append(row)
    except FileNotFoundError:
        pass  # If file doesn't exist, start with an empty list
    return expenses

# Save expenses to CSV file
def save_expenses(expenses):
    with open(FILENAME, 'w', newline='') as f:
        fieldnames = ['date', 'category', 'amount', 'description']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense)

# Add a new expense
def add_expenses(expenses):
    category = input("Enter category (e.g., Food, Travel, etc.): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d")
    expenses.append({
        'date': date,
        'category': category,
        'amount': amount,
        'description': description
    })
    print("✅ Expense added successfully!")

# View all expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print("\n--- All Expenses ---")
    for expense in expenses:
        print(f"{expense['date']} | {expense['category']} | Rs. {expense['amount']} | {expense['description']}")

# View total expenses by category
def view_by_category(expenses):
    totals = {}
    for expense in expenses:
        cat = expense['category']
        totals[cat] = totals.get(cat, 0) + expense['amount']
    
    print("\n--- Total Expenses by Category ---")
    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

# Main program
def main():
    expenses = load_expenses()
    
    while True:
        print("\n__Expense Tracker__")
        print("1. Add expense")
        print("2. View expenses")
        print("3. View by category")
        print("4. Save and exit")

        choice = input("Enter choice (1-4): ")

        if choice == '1':
            add_expenses(expenses)
            save_expenses(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            view_by_category(expenses)
        elif choice == '4':
            save_expenses(expenses)
            print("💾 Data saved. Goodbye!")
            break
        else:
            print("❌ Invalid option. Try again.")

# Run the program
if __name__ == "__main__":
    main()
