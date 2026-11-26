# SpendWise — Personal Expense Tracker

A command-line expense tracking application built with Python and SQLite. SpendWise helps users record, manage, search, and analyse personal expenses through a simple menu-driven interface.

## Features

- **Add Expenses:** Record expense title, amount, category, date, and optional notes.
- **View Expenses:** Display all saved expense records.
- **Update Expenses:** Modify existing expense details.
- **Delete Expenses:** Remove records with confirmation.
- **Search and Filter:** Find expenses by category and date range.
- **Spending Reports:** Calculate total expenses, total spending, average spending, and category-wise summaries.
- **CSV Export:** Export expense records to a CSV file compatible with spreadsheet applications.
- **Persistent Storage:** Store expense records in an SQLite database.

## Technologies Used

- Python 3
- SQLite
- CSV
- Python Standard Library

## Project Structure

```text
SpendWise/
│
├── database/
│   └── db.py
│
├── services/
│   └── expense_service.py
│
├── reports/
│   └── report_service.py
│
├── main.py
├── README.md
├── .gitignore
└── spendwise.db          # Created automatically
```

## Requirements

- Python 3.10 or later
- No external Python packages required.

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/MAKx-code/SpendWise.git
   ```

2. Open the project directory:

   ```bash
   cd SpendWise
   ```

3. Run the application:

   ```bash
   python main.py
   ```

The SQLite database and expenses table are initialized automatically when the application starts.

## Expense Storage

SpendWise uses SQLite for persistent storage.

Amounts are stored internally as integer paise to avoid floating-point precision errors. They are displayed in Indian Rupees (₹).

## CSV Export

Select **Export Expenses to CSV** from the main menu.

The application generates:

```text
expenses_export.csv
```

The exported file contains expense IDs, titles, amounts, categories, dates, notes, and creation timestamps.

## Learning Objectives

This project demonstrates practical use of:

- Python functions and modular programming
- SQLite database operations (CRUD)
- SQL queries and parameterized statements
- Input validation and exception handling
- File handling and CSV operations
- Python's `decimal` module
- Date handling and filtering
- Separation of database, service, and reporting logic

## Future Improvements

- Graphical user interface
- Monthly and yearly spending analytics
- Budget limits and alerts
- Expense visualizations
- User authentication

## Author

**MAKx-code**

GitHub: https://github.com/MAKx-code
