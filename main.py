
from datetime import date
from decimal import Decimal, InvalidOperation

from services.expense_service import (
    add_expense,
    get_all_expenses,
    update_expense,
    delete_expense,
    search_expenses
)
from reports.report_service import display_report, export_expenses_to_csv
from database.db import initialize_database


def add_expense_menu():
    """Collect expense details and save them."""

    print("\n========== ADD EXPENSE ==========")

    title = input("Enter expense title: ")
    category = input("Enter category: ")
    amount_input = input("Enter amount in rupees: ")

    try:
        amount = Decimal(amount_input)

        if not amount.is_finite() or amount <= 0:
            print("Amount must be greater than zero.")
            return

        if amount != amount.quantize(Decimal("0.01")):
            print("Amount cannot have more than two decimal places.")
            return

        amount_paise = int(amount * 100)

    except InvalidOperation:
        print("Please enter a valid amount.")
        return

    expense_date = input(
        f"Enter expense date (YYYY-MM-DD) "
        f"[Press Enter for {date.today()}]: "
    )

    if not expense_date.strip():
        expense_date = date.today().isoformat()

    notes = input("Enter notes (optional): ")

    try:
        expense_id = add_expense(
            title,
            amount_paise,
            category,
            expense_date,
            notes
        )

        print(f"\nExpense added successfully! ID: {expense_id}")

    except ValueError as error:
        print(f"Error: {error}")


def view_expenses_menu():
    """Display all saved expenses."""

    expenses = get_all_expenses()

    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No expenses recorded yet.")
        return

    for expense in expenses:
        amount_rupees = expense["amount_paise"] / 100

        print(f"\nID: {expense['id']}")
        print(f"Title: {expense['title']}")
        print(f"Amount: ₹{amount_rupees:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Date: {expense['expense_date']}")
        print(f"Notes: {expense['notes']}")

    print("\n==================================")


def update_expense_menu():
    """Collect details and update an existing expense."""

    print("\n========== UPDATE EXPENSE ==========")

    try:
        expense_id = int(input("Enter expense ID to update: "))
    except ValueError:
        print("Please enter a valid expense ID.")
        return

    expenses = get_all_expenses()
    existing = next(
        (expense for expense in expenses if expense["id"] == expense_id),
        None
    )

    if existing is None:
        print("Expense not found.")
        return

    print(f"Current title: {existing['title']}")
    title = input("Enter new title: ").strip() or existing["title"]

    print(f"Current category: {existing['category']}")
    category = input("Enter new category: ").strip() or existing["category"]

    print(f"Current amount: ₹{existing['amount_paise'] / 100:.2f}")
    amount_input = input("Enter new amount in rupees: ").strip()

    if amount_input:
        try:
            amount = Decimal(amount_input)

            if not amount.is_finite() or amount <= 0:
                print("Amount must be greater than zero.")
                return

            if amount != amount.quantize(Decimal("0.01")):
                print("Amount cannot have more than two decimal places.")
                return

            amount_paise = int(amount * 100)

        except InvalidOperation:
            print("Please enter a valid amount.")
            return
    else:
        amount_paise = existing["amount_paise"]

    print(f"Current date: {existing['expense_date']}")
    expense_date = input("Enter new date (YYYY-MM-DD): ").strip()
    if not expense_date:
        expense_date = existing["expense_date"]

    print(f"Current notes: {existing['notes']}")
    notes = input("Enter new notes: ").strip()
    if not notes:
        notes = existing["notes"]

    try:
        updated = update_expense(
            expense_id,
            title,
            amount_paise,
            category,
            expense_date,
            notes
        )

        if updated:
            print("Expense updated successfully.")
        else:
            print("Expense could not be updated.")

    except ValueError as error:
        print(f"Error: {error}")


def delete_expense_menu():
    """Delete an expense after confirmation."""

    print("\n========== DELETE EXPENSE ==========")

    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Please enter a valid expense ID.")
        return

    expenses = get_all_expenses()
    existing = next(
        (expense for expense in expenses if expense["id"] == expense_id),
        None
    )

    if existing is None:
        print("Expense not found.")
        return

    print(
        f"Selected: {existing['title']} "
        f"- ₹{existing['amount_paise'] / 100:.2f}"
    )

    confirmation = input("Are you sure you want to delete it? (y/n): ").strip().lower()

    if confirmation == "y":
        if delete_expense(expense_id):
            print("Expense deleted successfully.")
        else:
            print("Expense could not be deleted.")
    else:
        print("Deletion cancelled.")


def search_expenses_menu():
    """Search expenses by category or date range."""

    print("\n========== SEARCH EXPENSES ==========")
    print("Leave a field empty to skip that filter.")

    category = input("Enter category: ").strip() or None

    start_date = input("Enter start date (YYYY-MM-DD): ").strip() or None

    end_date = input("Enter end date (YYYY-MM-DD): ").strip() or None

    if start_date or end_date:
        try:
            if start_date:
                date.fromisoformat(start_date)

            if end_date:
                date.fromisoformat(end_date)

            if start_date and end_date and start_date > end_date:
                print("Start date cannot be after end date.")
                return

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format.")
            return

    expenses = search_expenses(
        category=category,
        start_date=start_date,
        end_date=end_date
    )

    print("\n========== SEARCH RESULTS ==========")

    if not expenses:
        print("No matching expenses found.")
        return

    for expense in expenses:
        print(f"\nID: {expense['id']}")
        print(f"Title: {expense['title']}")
        print(f"Amount: ₹{expense['amount_paise'] / 100:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Date: {expense['expense_date']}")
        print(f"Notes: {expense['notes']}")

    print("\n====================================")


def main():
    """Run the SpendWise application."""

    initialize_database()

    while True:
        
        
        print("\n================================")
        print("           SPENDWISE")
        print("     Personal Expense Tracker")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Spending Report")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Search Expenses")
        print("7. Export Expenses to CSV")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            add_expense_menu()

        elif choice == "2":
            view_expenses_menu()

        elif choice == "3":
            display_report()

        elif choice == "4":
            update_expense_menu()

        elif choice == "5":
            delete_expense_menu()

        elif choice == "6":
            search_expenses_menu()

        elif choice == "7":
            export_expenses_to_csv()

        elif choice == "8":
            print("\nThank you for using SpendWise!")
            break

        else:
            print("Invalid choice. Please select 1-8.")



if __name__ == "__main__":
    main()

