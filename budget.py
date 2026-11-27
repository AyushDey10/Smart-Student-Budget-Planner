
import calendar
from datetime import date, datetime


def get_current_month_expenses(expenses):
    """Return expenses recorded in the current month."""
    today = date.today()
    current_expenses = []

    for expense in expenses:
        try:
            expense_date = datetime.strptime(
                expense["date"], "%d-%m-%Y"
            ).date()

            if (
                expense_date.month == today.month
                and expense_date.year == today.year
            ):
                current_expenses.append(expense)

        except (ValueError, KeyError):
            continue

    return current_expenses


def calculate_total(expenses):
    """Calculate total expenditure for the current month."""
    current_expenses = get_current_month_expenses(expenses)
    total = 0

    for expense in current_expenses:
        total += expense["amount"]

    return total


def remaining_budget(monthly_budget, expenses):
    """Calculate the remaining monthly budget."""
    total = calculate_total(expenses)
    return monthly_budget - total


def budget_utilization(monthly_budget, expenses):
    """Calculate the percentage of budget already spent."""
    if monthly_budget <= 0:
        return 0

    total = calculate_total(expenses)
    return (total / monthly_budget) * 100


def average_daily_spending(expenses):
    """Calculate average daily spending in the current month."""
    today = date.today()
    total = calculate_total(expenses)

    return total / today.day


def remaining_daily_budget(monthly_budget, expenses):
    """Calculate the suggested daily spending limit."""
    today = date.today()
    days_in_month = calendar.monthrange(
        today.year, today.month
    )[1]

    days_remaining = days_in_month - today.day + 1

    remaining = remaining_budget(monthly_budget, expenses)

    return max(0, remaining / days_remaining)


def budget_alert(monthly_budget, expenses):
    """Display a budget status based on spending."""
    percentage = budget_utilization(monthly_budget, expenses)

    if percentage > 100:
        return "BUDGET EXCEEDED"

    elif percentage >= 80:
        return "WARNING: Budget is almost exhausted"

    else:
        return "Budget status: HEALTHY"


def display_budget_summary(monthly_budget, expenses):
    """Display the complete budget summary."""
    total = calculate_total(expenses)
    remaining = remaining_budget(monthly_budget, expenses)
    percentage = budget_utilization(monthly_budget, expenses)

    print("\n========== BUDGET SUMMARY ==========")
    print(f"Monthly Budget       : ₹{monthly_budget:.2f}")
    print(f"Total Expenditure    : ₹{total:.2f}")
    print(f"Remaining Budget     : ₹{remaining:.2f}")
    print(f"Budget Utilization   : {percentage:.2f}%")
    print(f"Average Daily Spend  : ₹{average_daily_spending(expenses):.2f}")
    print(f"Suggested Daily Limit: ₹{remaining_daily_budget(monthly_budget, expenses):.2f}")
    print("------------------------------------")
    print(budget_alert(monthly_budget, expenses))
    print("====================================")
