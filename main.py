import argparse
from datetime import date
from tracker import add_expense, list_expenses, total_spent, delete_expense
from reports import print_summary, print_chart


def cmd_add(args) -> None:
    d = args.date or date.today().isoformat()
    expense = add_expense(args.amount, args.category, d, args.note or "")
    print(
        f"Added #{expense['id']}: ${expense['amount']:.2f} "
        f"{expense['category']} on {expense['date']}"
    )


def cmd_list(args) -> None:
    expenses = list_expenses(args.month)
    if not expenses:
        print("No expenses found.")
        return

    print(f"\n{'ID':<4} {'Date':<11} {'Category':<12} {'Amount':>9}  Note")
    print("-" * 50)
    for e in expenses:
        print(
            f"{e['id']:<4} {e['date']:<11} {e['category']:<12} "
            f"${e['amount']:>8.2f}  {e['note']}"
        )
    print(f"\nTotal: ${total_spent(args.month):.2f}\n")


def cmd_summary(args) -> None:
    print_summary(args.month)


def cmd_chart(args) -> None:
    print_chart(args.month)


def cmd_delete(args) -> None:
    removed = delete_expense(args.id)
    if removed:
        print(
            f"Deleted #{removed['id']}: ${removed['amount']:.2f} "
            f"{removed['category']} on {removed['date']}"
        )
    else:
        print(f"Expense #{args.id} not found.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Expense Tracker")
    sub = parser.add_subparsers(dest="command", required=True)

    # add <amount> <category>
    p = sub.add_parser("add", help="Add an expense")
    p.add_argument("amount", type=float, help="Amount spent")
    p.add_argument("category", help="Category (e.g. food, transport)")
    p.add_argument("--date", help="Date YYYY-MM-DD (defaults to today)")
    p.add_argument("--note", default="", help="Optional note")
    p.set_defaults(func=cmd_add)

    # list [--month]
    p = sub.add_parser("list", help="List expenses")
    p.add_argument("--month", help="Filter by month YYYY-MM")
    p.set_defaults(func=cmd_list)

    # summary [--month]
    p = sub.add_parser("summary", help="Spending summary")
    p.add_argument("--month", help="Filter by month YYYY-MM")
    p.set_defaults(func=cmd_summary)

    # chart [--month]
    p = sub.add_parser("chart", help="Spending chart")
    p.add_argument("--month", help="Filter by month YYYY-MM")
    p.set_defaults(func=cmd_chart)

    # delete <id>
    p = sub.add_parser("delete", help="Delete an expense by ID")
    p.add_argument("id", type=int, help="Expense ID to delete")
    p.set_defaults(func=cmd_delete)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
