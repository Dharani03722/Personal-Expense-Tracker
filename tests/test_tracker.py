import os
import tempfile
from tracker import add_expense, list_expenses, summarize_by_category, total_spent


def test_add_and_list():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        tmpfile = f.name
    try:
        e1 = add_expense(10.50, "food", "2026-12-01", "breakfast", data_file=tmpfile)
        e2 = add_expense(25.00, "transport", "2026-12-02", "bus", data_file=tmpfile)
        e3 = add_expense(15.00, "food", "2026-12-03", "lunch", data_file=tmpfile)

        assert e1["id"] == 1
        assert e2["id"] == 2
        assert e3["id"] == 3

        all_expenses = list_expenses(data_file=tmpfile)
        assert len(all_expenses) == 3

        dec_expenses = list_expenses(month="2026-12", data_file=tmpfile)
        assert len(dec_expenses) == 3

        nov_expenses = list_expenses(month="2026-11", data_file=tmpfile)
        assert len(nov_expenses) == 0

        summary = summarize_by_category(month="2026-12", data_file=tmpfile)
        assert summary["food"] == 25.50
        assert summary["transport"] == 25.00

        assert total_spent(month="2026-12", data_file=tmpfile) == 50.50
    finally:
        os.unlink(tmpfile)
