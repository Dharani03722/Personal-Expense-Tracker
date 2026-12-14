import os
import tempfile
from storage import load_expenses, save_expenses


def test_save_and_load():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        tmpfile = f.name
    try:
        data = [
            {"id": 1, "amount": 5.0, "category": "food", "date": "2026-12-01", "note": "x"}
        ]
        save_expenses(data, data_file=tmpfile)
        loaded = load_expenses(data_file=tmpfile)
        assert loaded == data

        # non-existent file returns empty list
        assert load_expenses(data_file="/nonexistent/path/file.json") == []
    finally:
        os.unlink(tmpfile)
