import json
import sqlite3
import sys
from pathlib import Path

from motogp_tracker.cli import run
from motogp_tracker.database import MotoGPTracker


HERE = Path(__file__).parent
SETTINGS = HERE / "settings.json"


def load_settings():
    """Read the database settings from the project folder."""
    try:
        with open(SETTINGS, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        sys.exit("Copy settings.example.json to settings.json and try again.")


def main():
    settings = load_settings()
    database = HERE / settings["database"]
    tracker = MotoGPTracker(sqlite3.connect(database))
    try:
        run(tracker)
    finally:
        tracker.close()


if __name__ == "__main__":
    main()
