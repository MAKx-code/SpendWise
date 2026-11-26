
from datetime import datetime

from database.db import get_connection


def add_expense(title, amount_paise, category, expense_date, notes=""):
    """Save a new expense in the database."""

    title = title.strip()
    category = category.strip()
    notes = notes.strip()

    if not title:
        raise ValueError("Expense title cannot be empty.")

    if not category:
        raise ValueError("Category cannot be empty.")

    if isinstance(amount_paise, bool) or not isinstance(amount_paise, int):
        raise ValueError("Amount must be a whole number of paise.")

    if amount_paise <= 0:
        raise ValueError("Expense amount must be greater than zero.")

    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must use YYYY-MM-DD format.")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO expenses
            (title, amount_paise, category, expense_date, notes)
            VALUES (?, ?, ?, ?, ?)
            """,
            (title, amount_paise, category, expense_date, notes)
        )

        return cursor.lastrowid


def get_all_expenses():
    """Retrieve all expenses, newest dates first."""

    with get_connection() as connection:
        expenses = connection.execute(
            """
            SELECT *
            FROM expenses
            ORDER BY expense_date DESC, id DESC
            """
        ).fetchall()

    return expenses



def update_expense(expense_id, title, amount_paise, category, expense_date, notes=""):
    """Update an existing expense."""

    title = title.strip()
    category = category.strip()
    notes = notes.strip()

    if not title or not category:
        raise ValueError("Title and category cannot be empty.")

    if isinstance(amount_paise, bool) or not isinstance(amount_paise, int):
        raise ValueError("Amount must be a whole number of paise.")

    if amount_paise <= 0:
        raise ValueError("Expense amount must be greater than zero.")

    try:
        datetime.strptime(expense_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must use YYYY-MM-DD format.")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE expenses
            SET title = ?, amount_paise = ?, category = ?,
                expense_date = ?, notes = ?
            WHERE id = ?
            """,
            (title, amount_paise, category, expense_date, notes, expense_id)
        )

        return cursor.rowcount > 0



def delete_expense(expense_id):
    """Delete an expense using its ID."""

    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        return cursor.rowcount > 0


def search_expenses(category=None, start_date=None, end_date=None):
    """Search expenses using optional category and date filters."""

    query = "SELECT * FROM expenses WHERE 1=1"
    parameters = []

    if category:
        query += " AND LOWER(category) = LOWER(?)"
        parameters.append(category.strip())

    if start_date:
        query += " AND expense_date >= ?"
        parameters.append(start_date)

    if end_date:
        query += " AND expense_date <= ?"
        parameters.append(end_date)

    query += " ORDER BY expense_date DESC, id DESC"

    with get_connection() as connection:
        expenses = connection.execute(
            query,
            parameters
        ).fetchall()

    return expenses
