# Smart Student Budget Planner and Expense Analyzer

A Python-based expense management application designed to help students manage their monthly budgets, track daily expenses, and understand their spending habits.

The application provides budget calculations, category-wise expense analysis, monthly expenditure projections, and spending insights through a simple menu-driven interface.

## Features

- **Monthly Budget Management** – Set and save a monthly spending budget.
- **Expense Tracking** – Add expenses with dates, categories, amounts, and descriptions.
- **View Expenses** – Display all recorded expense entries.
- **Edit Expenses** – Update previously recorded expense details.
- **Delete Expenses** – Remove unwanted expense records.
- **Budget Summary** – View total expenditure, remaining budget, and budget utilization.
- **Category-wise Analysis** – Calculate spending across different expense categories.
- **Highest Spending Category** – Identify the category with the highest expenditure.
- **Monthly Projection** – Estimate monthly expenditure using average daily spending.
- **Spending Insights** – Get basic insights based on current spending patterns.
- **Budget Alerts** – Identify healthy, warning, and exceeded budget conditions.
- **Input Validation** – Handle invalid amounts, dates, categories, and menu choices.
- **Persistent Storage** – Save expense records and budget information using CSV and text files.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| CSV Module | Store and retrieve expense records |
| File Handling | Save budget and expense data |
| Datetime Module | Handle dates and monthly calculations |
| Lists and Dictionaries | Organize and process expense records |
| Functions and Modules | Maintain modular program structure |

**Dependencies:** Python standard library only. No external packages are required.

## Project Structure

```text
Smart-Student-Budget-Planner/
│
├── main.py                 # Main application and menu
├── budget.py               # Budget calculations and alerts
├── expenses.py             # Add, view, edit, and delete expenses
├── analysis.py             # Category analysis and spending insights
├── storage.py              # File storage and data management
│
├── data/
│   ├── expenses.csv        # Stored expense records
│   └── budget.txt          # Saved monthly budget
│
├── screenshots/            # Application screenshots
│
├── README.md               # Project documentation
└── requirements.txt        # Dependency information
```

## Getting Started

### 1. Prerequisites

Install Python 3 on your computer.

Check whether Python is installed:

```powershell
python --version
```

### 2. Clone the Repository

```powershell
git clone https://github.com/YOUR_GITHUB_USERNAME/Smart-Student-Budget-Planner.git
```

### 3. Open the Project Directory

```powershell
cd Smart-Student-Budget-Planner
```

### 4. Run the Application

```powershell
python main.py
```

The main menu will appear in the terminal.

## Application Menu

The application provides nine options:

```text
========== SMART STUDENT BUDGET PLANNER ==========

1. Set Monthly Budget
2. Add New Expense
3. View All Expenses
4. View Budget Summary
5. Category-wise Analysis
6. Monthly Projection and Insights
7. Edit Expense
8. Delete Expense
9. Exit
```

Select an option by entering its corresponding number.

## Expense Categories

Expenses can be recorded under the following categories:

- Food
- Transport
- Education
- Entertainment
- Shopping
- Other

## Budget Calculations

The application performs the following calculations.

**1. Total Expenses**

Total expenditure is calculated by adding the recorded expenses for the current month.

\[
\text{Total Expenses}=\sum \text{Expense Amounts}
\]

**2. Remaining Budget**

\[
\text{Remaining Budget}=\text{Monthly Budget}-\text{Total Expenses}
\]

**3. Budget Utilization**

\[
\text{Budget Utilization}=
\frac{\text{Total Expenses}}{\text{Monthly Budget}}\times100
\]

**4. Average Daily Spending**

\[
\text{Average Daily Spending}=
\frac{\text{Total Expenses}}{\text{Current Day of Month}}
\]

**5. Monthly Expenditure Projection**

\[
\text{Projected Expenditure}=
\text{Average Daily Spending}\times\text{Days in Month}
\]

## Budget Alert System

The application determines the budget status based on utilization:

| Budget Utilization | Status |
|---|---|
| Below 80% | Healthy Budget |
| 80% to 100% | Budget Warning |
| Above 100% | Budget Exceeded |

## Data Storage

The application uses local files to maintain data between sessions.

- `data/expenses.csv` stores expense records.
- `data/budget.txt` stores the monthly budget.

The storage module automatically initializes the required data directory and expense CSV file when needed.

**Note:** The application stores data locally. It does not currently use an online database or cloud synchronization.

## Screenshots

Add your application screenshots to the `screenshots/` directory and display them here.

### Main Menu

![Main Menu](screenshots/01_main_menu.png)

### Expense Records

![Expense Records](screenshots/02_expense_records.png)

### Budget Summary

![Budget Summary](screenshots/03_budget_summary.png)

### Category-wise Analysis

![Category Analysis](screenshots/04_category_analysis.png)

### Monthly Projection and Insights

![Monthly Insights](screenshots/05_monthly_insights.png)

### Input Validation

![Input Validation](screenshots/06_input_validation.png)

### Edit Expense

![Edit Expense](screenshots/07_edit_expense.png)

### Delete Expense

![Delete Expense](screenshots/08_delete_expense.png)

## Testing

The application was tested with different valid and invalid inputs.

Tested scenarios include:

- Setting a valid monthly budget.
- Rejecting zero and negative budget values.
- Adding valid expense records.
- Rejecting invalid expense amounts.
- Validating expense categories and dates.
- Viewing, editing, and deleting expenses.
- Checking budget calculations.
- Generating category-wise analysis.
- Generating monthly expenditure projections.
- Saving and retrieving data from local files.

Python compilation was also checked using:

```powershell
python -m compileall -q .
```

## Limitations

- The application currently uses a command-line interface.
- Data is stored locally on the user's computer.
- It supports one locally stored budget rather than multiple user accounts.
- Monthly projections are estimates based on recorded spending.
- It does not currently provide automatic bank transaction integration.

## Future Improvements

Possible improvements include:

- Graphical user interface (GUI).
- Interactive charts and dashboards.
- User authentication.
- Database integration.
- PDF and Excel report generation.
- Recurring expense management.
- Budget notifications.
- More advanced spending predictions.

## Academic Project Information

**Project:** Smart Student Budget Planner and Expense Analyzer  
**Course:** Computational Thinking and Programming (2026CSAE100)  
**University:** Bennett University  
**Academic Year:** 2026–2027  
**Semester:** Odd Semester  
**Project Type:** Experiential Learning Collaborative Problem-Solving Project

## Team Members

- Ayush Dey
- Neeraj Kumar Sharma
- Aditya Awasthi
- Daksh Chouhan
- Kartik

## GitHub Repository

[Smart Student Budget Planner and Expense Analyzer](https://github.com/YOUR_GITHUB_USERNAME/Smart-Student-Budget-Planner)

## Acknowledgements

We would like to thank Bennett University and our course instructor for providing the opportunity to develop this project as part of the Computational Thinking and Programming course.

This project helped us apply Python programming, computational thinking, problem decomposition, algorithm design, and data analysis to a practical real-world problem.