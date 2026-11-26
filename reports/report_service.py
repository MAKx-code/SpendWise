import csv
from pathlib import Path
from database.db import get_connection


def get_total_spending():
    """Calculate total spending across all expenses."""

    with get_connection() as connection:
        result = connection.execute(
            "SELECT COALESCE(SUM(amount_paise), 0) FROM expenses"
        ).fetchone()

    return result[0]


def get_expense_count():
    """Count the total number of expenses."""

    with get_connection() as connection:
        result = connection.execute(
            "SELECT COUNT(*) FROM expenses"
        ).fetchone()

    return result[0]


def get_average_spending():
    """Calculate the average expense amount."""

    with get_connection() as connection:
        result = connection.execute(
            "SELECT COALESCE(AVG(amount_paise), 0) FROM expenses"
        ).fetchone()

    return result[0]


def get_category_summary():
    """Calculate spending for each category."""

    with get_connection() as connection:
        results = connection.execute(
            """
            SELECT category, SUM(amount_paise) AS total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC
            """
        ).fetchall()

    return results


def display_report():
    """Display the complete spending report."""

    total = get_total_spending()
    count = get_expense_count()
    average = get_average_spending()
    categories = get_category_summary()

    print("\n========== SPENDWISE REPORT ==========")
    print(f"Total expenses: {count}")
    print(f"Total spending: ₹{total / 100:.2f}")
    print(f"Average expense: ₹{average / 100:.2f}")

    print("\nCategory-wise spending:")

    if not categories:
        print("No expenses recorded yet.")
    else:
        for item in categories:
            print(f"{item['category']}: ₹{item['total'] / 100:.2f}")

    print("=====================================")



def export_expenses_to_csv():
    """Export all expenses to a CSV file."""

    base_dir = Path(__file__).resolve().parent.parent
    export_path = base_dir / "expenses_export.csv"

    with get_connection() as connection:
        expenses = connection.execute(
            """
            SELECT id, title, amount_paise, category,
                   expense_date, notes, created_at
            FROM expenses
            ORDER BY expense_date DESC, id DESC
            """
        ).fetchall()

    fieldnames = [
        "id",
        "title",
        "amount",
        "category",
        "expense_date",
        "notes",
        "created_at"
    ]

    with export_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for expense in expenses:
            writer.writerow({
                "id": expense["id"],
                "title": expense["title"],
                "amount": f"{expense['amount_paise'] / 100:.2f}",
                "category": expense["category"],
                "expense_date": expense["expense_date"],
                "notes": expense["notes"],
                "created_at": expense["created_at"]
            })

    print(f"Expenses exported successfully to: {export_path}")
