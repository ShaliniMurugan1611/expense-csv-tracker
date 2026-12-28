import csv
from pathlib import Path


def load_expenses(path):
    """Load expenses from a CSV file and convert amounts to floats."""
    expenses = []

    try:
        with open(path, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_columns = {"date", "category", "description", "amount"}
            if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                raise ValueError(
                    "CSV must contain these columns: date, category, description, amount"
                )

            for line_number, row in enumerate(reader, start=2):
                try:
                    row["amount"] = float(row["amount"])
                except (TypeError, ValueError):
                    raise ValueError(
                        f"Invalid amount on CSV line {line_number}: {row['amount']!r}"
                    )
                expenses.append(row)

    except FileNotFoundError:
        print(f"Error: Could not find the file: {path}")
        return []

    return expenses


def total_spent(expenses):
    """Return the total amount spent."""
    return sum(expense["amount"] for expense in expenses)


def totals_by_category(expenses):
    """Return a dictionary containing the total spent in each category."""
    totals = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        totals[category] = totals.get(category, 0.0) + amount
    return totals


def biggest_expense(expenses):
    """Return the largest expense, or None when there are no expenses."""
    if not expenses:
        return None
    return max(expenses, key=lambda expense: expense["amount"])


def show_all(expenses):
    """Print all expenses in aligned columns."""
    if not expenses:
        print("No expenses to show.")
        return

    print(f"{'DATE':<12} {'CATEGORY':<14} {'DESCRIPTION':<28} {'AMOUNT':>10}")
    print("-" * 68)
    for expense in expenses:
        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<14} "
            f"{expense['description'][:28]:<28} "
            f"{expense['amount']:>10.2f}"
        )


def show_category_totals(expenses):
    """Print spending totals grouped by category."""
    totals = totals_by_category(expenses)
    if not totals:
        print("No category totals available.")
        return

    print(f"{'CATEGORY':<18} {'TOTAL':>12}")
    print("-" * 31)
    for category, amount in sorted(totals.items()):
        print(f"{category:<18} {amount:>12.2f}")
    print("-" * 31)
    print(f"{'OVERALL':<18} {total_spent(expenses):>12.2f}")


def main():
    csv_path = Path(__file__).parent / "data" / "expenses.csv"
    expenses = load_expenses(csv_path)

    if not expenses:
        print("No expense data loaded. Add valid rows to data/expenses.csv.")
        return

    while True:
        print("\n====== EXPENSE TRACKER ======")
        print("1) Show all expenses")
        print("2) Show totals by category")
        print("3) Show biggest expense")
        print("4) Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            show_all(expenses)
        elif choice == "2":
            show_category_totals(expenses)
        elif choice == "3":
            expense = biggest_expense(expenses)
            if expense:
                print(
                    f"\nBiggest expense: {expense['description']} "
                    f"({expense['category']}) on {expense['date']} "
                    f"- {expense['amount']:.2f}"
                )
        elif choice == "4":
            print("Goodbye! Keep tracking your spending.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
