
import csv
import os

DATA_FOLDER = "data"
EXPENSE_FILE = os.path.join(DATA_FOLDER, "expenses.csv")
BUDGET_FILE = os.path.join(DATA_FOLDER, "budget.txt")


def initialize_storage():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    if not os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, "w", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["date", "category", "amount", "description"]
            )
            writer.writeheader()


def save_expense(expense):
    initialize_storage()

    with open(EXPENSE_FILE, "a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount", "description"]
        )
        writer.writerow(expense)


def load_expenses():
    initialize_storage()
    expenses = []

    try:
        with open(EXPENSE_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

    except (ValueError, OSError, KeyError):
        print("Warning: Some expense data could not be loaded.")

    return expenses


def save_budget(budget):
    initialize_storage()

    with open(BUDGET_FILE, "w") as file:
        file.write(str(budget))


def load_budget():
    initialize_storage()

    if not os.path.exists(BUDGET_FILE):
        return 0.0

    try:
        with open(BUDGET_FILE, "r") as file:
            return float(file.read().strip())

    except (ValueError, OSError):
        return 0.0


def save_all_expenses(expenses):
    """Replace the CSV records with the updated expense list."""
    initialize_storage()

    with open(EXPENSE_FILE, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount", "description"]
        )

        writer.writeheader()
        writer.writerows(expenses)
