
import calendar
from datetime import date

from budget import (
    calculate_total,
    average_daily_spending,
    get_current_month_expenses
)


def calculate_category_totals(expenses):
    """Calculate spending for each category in the current month."""
    current_expenses = get_current_month_expenses(expenses)
    category_totals = {}

    for expense in current_expenses:
        category = expense["category"]
        amount = expense["amount"]

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    return category_totals


def category_analysis(expenses):
    """Display category-wise expenditure."""
    category_totals = calculate_category_totals(expenses)

    print("\n========== CATEGORY ANALYSIS ==========")

    if not category_totals:
        print("No expenses available for analysis.")
        return {}

    for category, amount in category_totals.items():
        print(f"{category:<20}: ₹{amount:.2f}")

    print("=" * 40)
    return category_totals


def highest_spending_category(expenses):
    """Identify the category with the highest expenditure."""
    category_totals = calculate_category_totals(expenses)

    if not category_totals:
        print("\nNo expenses available for analysis.")
        return None

    highest_category = max(
        category_totals,
        key=category_totals.get
    )

    print("\n========== HIGHEST SPENDING ==========")
    print(f"Category: {highest_category}")
    print(f"Amount  : ₹{category_totals[highest_category]:.2f}")

    return highest_category


def project_monthly_expenditure(expenses):
    """Estimate expenditure by the end of the current month."""
    today = date.today()

    days_in_month = calendar.monthrange(
        today.year, today.month
    )[1]

    average = average_daily_spending(expenses)
    projected_amount = average * days_in_month

    print("\n========== MONTHLY PROJECTION ==========")
    print(f"Current Daily Average : ₹{average:.2f}")
    print(f"Projected Expenditure : ₹{projected_amount:.2f}")
    print("========================================")

    return projected_amount


def spending_insights(monthly_budget, expenses):
    """Generate spending recommendations."""
    total = calculate_total(expenses)
    category_totals = calculate_category_totals(expenses)

    print("\n========== SPENDING INSIGHTS ==========")

    if total == 0:
        print("Record expenses to receive spending insights.")
        return

    percentage = (
        (total / monthly_budget) * 100
        if monthly_budget > 0 else 0
    )

    print(f"Budget Used: {percentage:.2f}%")

    if percentage > 100:
        print("Recommendation: You have exceeded your budget.")
    elif percentage >= 80:
        print("Recommendation: Reduce unnecessary spending.")
    else:
        print("Recommendation: Spending is currently within budget.")

    if category_totals:
        highest = max(category_totals, key=category_totals.get)
        print(f"Highest spending category: {highest}")

    days_in_month = calendar.monthrange(
        date.today().year, date.today().month
    )[1]

    projected = average_daily_spending(expenses) * days_in_month

    if monthly_budget > 0 and projected > monthly_budget:
        print("Warning: Projected spending may exceed your budget.")
    elif monthly_budget > 0:
        print("Projected spending is within your budget.")

    print("=======================================")
