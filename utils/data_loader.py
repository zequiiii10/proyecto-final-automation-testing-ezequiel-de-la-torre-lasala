import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def load_data(filename):
    """Lee datos externos independientemente del directorio actual."""
    with (DATA_DIR / filename).open(encoding="utf-8") as file:
        return json.load(file)
