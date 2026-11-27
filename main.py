
from storage import (
    initialize_storage,
    load_budget,
    save_budget,
    load_expenses
)

from expenses import (
    add_expense,
    view_expenses,
    edit_expense,
    delete_expense
)

from budget import (
    get_current_month_expenses,
    display_budget_summary
)

from analysis import (
    category_analysis,
    highest_spending_category,
    project_monthly_expenditure,
    spending_insights
)


def set_monthly_budget():
    """Ask the user to enter and save a monthly budget."""
    while True:
        try:
            amount = float(input("\nEnter your monthly budget (₹): "))

            if amount <= 0:
                print("Budget must be greater than zero.")
                continue

            save_budget(amount)
            print(f"Monthly budget set to ₹{amount:.2f}")
            return amount

        except ValueError:
            print("Invalid input. Please enter a valid amount.")


def display_menu():
    print("\n" + "=" * 45)
    print("       SMART STUDENT BUDGET PLANNER")
    print("          AND EXPENSE ANALYZER")
    print("=" * 45)
    print("1. Set Monthly Budget")
    print("2. Add New Expense")
    print("3. View All Expenses")
    print("4. View Budget Summary")
    print("5. Category-wise Analysis")
    print("6. Monthly Projection and Insights")
    print("7. Edit Expense")
    print("8. Delete Expense")
    print("9. Exit")
    print("=" * 45)


def main():
    initialize_storage()

    monthly_budget = load_budget()
    expenses = load_expenses()

    print("\nWelcome to Smart Student Budget Planner!")

    while True:
        display_menu()

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            monthly_budget = set_monthly_budget()

        elif choice == "2":
            add_expense(expenses)

        elif choice == "3":
            view_expenses(expenses)

        elif choice == "4":
            if monthly_budget <= 0:
                print("\nPlease set your monthly budget first.")
            else:
                current_expenses = get_current_month_expenses(expenses)
                display_budget_summary(monthly_budget, current_expenses)

        elif choice == "5":
            current_expenses = get_current_month_expenses(expenses)
            category_analysis(current_expenses)
            highest_spending_category(current_expenses)

        elif choice == "6":
            if monthly_budget <= 0:
                print("\nPlease set your monthly budget first.")
            else:
                current_expenses = get_current_month_expenses(expenses)
                project_monthly_expenditure(current_expenses)
                spending_insights(monthly_budget, current_expenses)

        elif choice == "7":
            edit_expense(expenses)

        elif choice == "8":
            delete_expense(expenses)

        elif choice == "9":
            print("\nThank you for using Smart Student Budget Planner!")
            print("Your expenses have been saved.")
            break

        else:
            print("\nInvalid choice. Please select a number between 1 and 9.")

if __name__ == "__main__":
    main()
