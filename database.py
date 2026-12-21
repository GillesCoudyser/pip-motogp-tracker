from dataclasses import dataclass


SCHEMA = """
CREATE TABLE IF NOT EXISTS rider (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    team TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS race_result (
    id         INTEGER PRIMARY KEY,
    rider_id   INTEGER NOT NULL REFERENCES rider(id),
    grand_prix TEXT NOT NULL,
    position   INTEGER NOT NULL CHECK (position >= 1),
    points     INTEGER NOT NULL CHECK (points >= 0)
);
"""


class RiderNotFoundError(Exception):
    """Raised when a rider id is not in the database."""


@dataclass
class Rider:
    id: int
    name: str
    team: str


class MotoGPTracker:
    def __init__(self, connection):
        self._connection = connection
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.executescript(SCHEMA)

    def add_rider(self, name, team):
        """Save a rider and return it with its new id."""
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO rider (name, team) VALUES (?, ?)",
                (name, team))
        return Rider(cursor.lastrowid, name, team)

    def get_rider(self, rider_id):
        """Find a rider by id or raise RiderNotFoundError."""
        row = self._connection.execute(
            "SELECT id, name, team FROM rider WHERE id = ?", (rider_id,)).fetchone()
        if row is None:
            raise RiderNotFoundError(f"There is no rider {rider_id}.")
        return Rider(*row)

    def close(self):
        self._connection.close()
