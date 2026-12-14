from typing import Optional
from tracker import summarize_by_category, total_spent


def print_summary(
    month: Optional[str] = None,
    data_file: str = "data/expenses.json",
) -> None:
    """Print a category-wise spending summary to the console."""
    summary = summarize_by_category(month, data_file)
    total = total_spent(month, data_file)
    label = month or "all time"

    print(f"\n=== Spending Summary ({label}) ===")
    if not summary:
        print("No expenses recorded.")
        print(f"Total: $0.00\n")
        return

    for category, amount in summary.items():
        print(f"  {category.capitalize():<15} ${amount:>10.2f}")
    print(f"  {'TOTAL':<15} ${total:>10.2f}\n")


def print_chart(
    month: Optional[str] = None,
    data_file: str = "data/expenses.json",
) -> None:
    """Print a text bar chart of spending by category directly to the CLI."""
    summary = summarize_by_category(month, data_file)
    if not summary:
        print("\nNo expenses to chart.\n")
        return

    label = month or "all time"
    max_amount = max(summary.values())
    max_label = max(len(c) for c in summary)
    bar_width = 40

    print(f"\n=== Spending by Category ({label}) ===\n")

    for category, amount in summary.items():
        bar_len = int((amount / max_amount) * bar_width) if max_amount > 0 else 0
        bar = "#" * bar_len
        label_str = category.capitalize().ljust(max_label)
        print(f"  {label_str} |{bar} ${amount:.2f}")

    print()
