
from datetime import datetime
from storage import save_expense, load_expenses, save_all_expenses

CATEGORIES = [
    "Food",
    "Transport",
    "Education",
    "Entertainment",
    "Shopping",
    "Other"
]


def add_expense(expenses):
    print("\n========== ADD EXPENSE ==========")

    while True:
        try:
            amount = float(input("Enter expense amount (₹): "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    print("\nSelect Category:")

    for i, category in enumerate(CATEGORIES, start=1):
        print(f"{i}. {category}")

    while True:
        try:
            choice = int(input("Enter category number: "))

            if 1 <= choice <= len(CATEGORIES):
                category = CATEGORIES[choice - 1]
                break

            print("Invalid category choice.")

        except ValueError:
            print("Please enter a valid number.")

    while True:
        date = input("Enter date (DD-MM-YYYY) or press Enter for today: ")

        if date == "":
            date = datetime.now().strftime("%d-%m-%Y")
            break

        try:
            datetime.strptime(date, "%d-%m-%Y")
            break

        except ValueError:
            print("Invalid date. Use DD-MM-YYYY.")

    description = input("Enter description: ").strip()

    if description == "":
        description = "No description"

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)
    save_expense(expense)

    print("\nExpense added successfully!")
    print(f"Category: {category}")
    print(f"Amount: ₹{amount:.2f}")


def view_expenses(expenses):
    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("-" * 75)
    print(f"{'No.':<5}{'Date':<15}{'Category':<18}{'Amount':<15}{'Description'}")
    print("-" * 75)

    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i:<5}"
            f"{expense['date']:<15}"
            f"{expense['category']:<18}"
            f"₹{expense['amount']:<14.2f}"
            f"{expense['description']}"
        )

    print("-" * 75)


def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        choice = int(input("\nEnter expense number to delete: "))

        if choice < 1 or choice > len(expenses):
            print("Invalid expense number.")
            return

        deleted = expenses.pop(choice - 1)
        save_all_expenses(expenses)

        print(f"Deleted expense: {deleted['description']}")

    except ValueError:
        print("Please enter a valid number.")


def edit_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        choice = int(input("\nEnter expense number to edit: "))

        if choice < 1 or choice > len(expenses):
            print("Invalid expense number.")
            return

        expense = expenses[choice - 1]

        print("\nPress Enter to keep the existing value.")

        amount = input(f"Amount (₹{expense['amount']}): ").strip()

        if amount:
            new_amount = float(amount)

            if new_amount <= 0:
                print("Amount must be greater than zero.")
                return

            expense["amount"] = new_amount

        print("\nCategories:")

        for i, category in enumerate(CATEGORIES, start=1):
            print(f"{i}. {category}")

        category = input(
            f"Category ({expense['category']}) - enter number: "
        ).strip()

        if category:
            category_choice = int(category)

            if not 1 <= category_choice <= len(CATEGORIES):
                print("Invalid category.")
                return

            expense["category"] = CATEGORIES[category_choice - 1]

        new_date = input(f"Date ({expense['date']}): ").strip()

        if new_date:
            datetime.strptime(new_date, "%d-%m-%Y")
            expense["date"] = new_date

        description = input(
            f"Description ({expense['description']}): "
        ).strip()

        if description:
            expense["description"] = description

        save_all_expenses(expenses)
        print("\nExpense updated successfully!")

    except ValueError:
        print("Invalid input. Please check your amount, category or date.")
