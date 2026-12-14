from datetime import datetime
from typing import List, Dict, Any, Optional
from storage import load_expenses, save_expenses, DEFAULT_DATA_FILE


def _next_id(expenses: List[Dict[str, Any]]) -> int:
    """Generate the next available expense ID."""
    if not expenses:
        return 1
    return max(e.get("id", 0) for e in expenses) + 1


def add_expense(
    amount: float,
    category: str,
    date: str,
    note: str = "",
    data_file: str = DEFAULT_DATA_FILE,
) -> Dict[str, Any]:
    """Add a new expense and persist it. Returns the created expense dict."""
    # Validate date format (YYYY-MM-DD)
    datetime.strptime(date, "%Y-%m-%d")

    expenses = load_expenses(data_file)
    expense = {
        "id": _next_id(expenses),
        "amount": float(amount),
        "category": category.strip().lower(),
        "date": date,
        "note": note.strip(),
    }
    expenses.append(expense)
    save_expenses(expenses, data_file)
    return expense


def list_expenses(
    month: Optional[str] = None,
    data_file: str = DEFAULT_DATA_FILE,
) -> List[Dict[str, Any]]:
    """Return all expenses, optionally filtered by month (YYYY-MM)."""
    expenses = load_expenses(data_file)
    if month:
        expenses = [e for e in expenses if e["date"].startswith(month)]
    return sorted(expenses, key=lambda e: e["date"])


def summarize_by_category(
    month: Optional[str] = None,
    data_file: str = DEFAULT_DATA_FILE,
) -> Dict[str, float]:
    """Return total spending per category, optionally filtered by month."""
    expenses = list_expenses(month, data_file)
    summary: Dict[str, float] = {}
    for e in expenses:
        summary[e["category"]] = summary.get(e["category"], 0.0) + e["amount"]
    return dict(sorted(summary.items(), key=lambda x: x[1], reverse=True))


def total_spent(
    month: Optional[str] = None,
    data_file: str = DEFAULT_DATA_FILE,
) -> float:
    """Return total spending, optionally filtered by month."""
    return sum(e["amount"] for e in list_expenses(month, data_file))


def delete_expense(
    expense_id: int,
    data_file: str = DEFAULT_DATA_FILE,
) -> bool:
    """Delete an expense by ID. Returns True if deleted, False if not found."""
    expenses = load_expenses(data_file)
    for i, e in enumerate(expenses):
        if e.get("id") == expense_id:
            removed = expenses.pop(i)
            save_expenses(expenses, data_file)
            return removed
    return False
