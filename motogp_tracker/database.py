from motogp_tracker.models import Rider, RiderNotFoundError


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


class MotoGPTracker:
    def __init__(self, connection):
        self._connection = connection
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.executescript(SCHEMA)

    def has_riders(self):
        row = self._connection.execute("SELECT id FROM rider").fetchone()
        return row is not None

    def add_rider(self, name, team):
        """Save a rider and return it with its new id."""
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO rider (name, team) VALUES (?, ?)",
                (name, team))
        return Rider(cursor.lastrowid, name, team)

    def get_all_riders(self):
        """Return all riders in ID order."""
        return self._connection.execute(
            "SELECT id, name, team FROM rider ORDER BY id").fetchall()

    def get_rider(self, rider_id):
        """Find a rider by id or raise RiderNotFoundError."""
        row = self._connection.execute(
            "SELECT id, name, team FROM rider WHERE id = ?", (rider_id,)).fetchone()
        if row is None:
            raise RiderNotFoundError(f"There is no rider {rider_id}.")
        return Rider(*row)

    def get_rider_by_name(self, name):
        """Find a rider by full name or raise RiderNotFoundError."""
        row = self._connection.execute(
            "SELECT id, name, team FROM rider WHERE name = ?", (name,)).fetchone()
        if row is None:
            raise RiderNotFoundError(f"There is no rider named {name}.")
        return Rider(*row)

    def add_race_result(self, rider_id, grand_prix, position, points):
        """Save a race result for an existing rider."""
        self.get_rider(rider_id)
        with self._connection:
            self._connection.execute(
                "INSERT INTO race_result (rider_id, grand_prix, position, points) "
                "VALUES (?, ?, ?, ?)",
                (rider_id, grand_prix, position, points))

    def get_race_results(self, rider_id):
        """Return a rider's results in the order they were added."""
        self.get_rider(rider_id)
        return self._connection.execute(
            "SELECT grand_prix, position, points FROM race_result "
            "WHERE rider_id = ? ORDER BY id", (rider_id,)).fetchall()

    def get_grand_prix_results(self, grand_prix):
        """Return the riders and points for one Grand Prix in finishing order."""
        return self._connection.execute("""
            SELECT rider.name, race_result.position, race_result.points
            FROM rider
            JOIN race_result ON rider.id = race_result.rider_id
            WHERE race_result.grand_prix = ? COLLATE NOCASE
            ORDER BY race_result.position
        """, (grand_prix,)).fetchall()

    def get_standings(self):
        """Return riders ordered by total Grand Prix points."""
        return self._connection.execute("""
            SELECT rider.name, rider.team, SUM(race_result.points) AS total_points
            FROM rider
            JOIN race_result ON rider.id = race_result.rider_id
            GROUP BY rider.id
            ORDER BY total_points DESC, rider.name ASC
        """).fetchall()

    def close(self):
        self._connection.close()
