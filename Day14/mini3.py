# Expense Tracker Mini Project
# Features:
# 1. Add expenses (Category, Amount, Date)
# 2. View all expenses
# 3. Get total expenditure
# 4. Store expenses in a file (expenses.txt)

def add_expense():
    """Add a new expense entry to the file."""
    category = input("Enter expense category: ")
    amount = input("Enter amount: ")
    date = input("Enter date (DD-MM-YYYY): ")

    with open("expenses.txt", "a") as file:
        file.write(f"{category},{amount},{date}\n")

    print("✅ Expense added successfully!\n")


def view_expenses():
    """Display all recorded expenses."""
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

        if not expenses:
            print("No expenses recorded yet.\n")
            return

        print("\n--- All Expenses ---")
        for line in expenses:
            category, amount, date = line.strip().split(",")
            print(f"Category: {category} | Amount: ₹{amount} | Date: {date}")
        print()
    except FileNotFoundError:
        print("No expense file found. Add some expenses first!\n")


def total_expenditure():
    """Calculate and display the total amount spent."""
    total = 0
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                _, amount, _ = line.strip().split(",")
                total += float(amount)
        print(f"\n💰 Total Expenditure: ₹{total:.2f}\n")
    except FileNotFoundError:
        print("No expense file found. Add some expenses first!\n")
    except ValueError:
        print("Error reading amounts. Check your file format.\n")


def main():
    """Main program menu."""
    while True:
        print("===== EXPENSE TRACKER MENU =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Expenditure")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            total_expenditure()
        elif choice == '4':
            print("Thank you for using the Expense Tracker! 👋")
            break
        else:
            print("Invalid choice! Please enter 1-4.\n")


if __name__ == "__main__":
    main()
