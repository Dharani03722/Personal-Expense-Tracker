import json
import os
from typing import List, Dict, Any

DEFAULT_DATA_FILE = "data/expenses.json"


def ensure_data_dir(data_file: str = DEFAULT_DATA_FILE) -> None:
    """Create the directory for the data file if it doesn't exist."""
    directory = os.path.dirname(data_file)
    if directory:
        os.makedirs(directory, exist_ok=True)


def load_expenses(data_file: str = DEFAULT_DATA_FILE) -> List[Dict[str, Any]]:
    """Load all expenses from the JSON data file."""
    if not os.path.exists(data_file):
        return []
    with open(data_file, "r", encoding="utf-8") as f:
        content = f.read().strip()
        if not content:
            return []
        return json.loads(content)


def save_expenses(expenses: List[Dict[str, Any]], data_file: str = DEFAULT_DATA_FILE) -> None:
    """Save all expenses to the JSON data file."""
    ensure_data_dir(data_file)
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)
