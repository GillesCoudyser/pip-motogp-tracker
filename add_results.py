import sqlite3

from database import MotoGPTracker, RiderNotFoundError
from main import HERE, load_settings


THAILAND_GP = [
    ("Marco Bezzecchi", 1, 25),
    ("Pedro Acosta", 2, 20),
    ("Raúl Fernández", 3, 16),
    ("Jorge Martín", 4, 13),
    ("Ai Ogura", 5, 11),
    ("Fabio Di Giannantonio", 6, 10),
    ("Brad Binder", 7, 9),
    ("Franco Morbidelli", 8, 8),
    ("Francesco Bagnaia", 9, 7),
    ("Luca Marini", 10, 6),
    ("Johann Zarco", 11, 5),
    ("Enea Bastianini", 12, 4),
    ("Diogo Moreira", 13, 3),
    ("Fabio Quartararo", 14, 2),
    ("Álex Rins", 15, 1),
    ("Maverick Viñales", 16, 0),
    ("Toprak Razgatlıoğlu", 17, 0),
    ("Jack Miller", 18, 0),
    ("Michele Pirro", 19, 0)
]


def add_results(tracker, grand_prix, results):
    added = 0
    for name, position, points in results:
        rider = tracker.get_rider_by_name(name)
        races = [race for race, pos, pts in tracker.get_race_results(rider.id)]
        if grand_prix not in races:
            tracker.add_race_result(rider.id, grand_prix, position, points)
            added += 1
    print(f"Added {added} results for {grand_prix}.")


def main():
    settings = load_settings()
    tracker = MotoGPTracker(sqlite3.connect(HERE / settings["database"]))
    try:
        if not tracker.has_riders():
            print("Run python add_riders.py first.")
            return

        try:
            tracker.get_rider_by_name("Michele Pirro")
        except RiderNotFoundError:
            tracker.add_rider("Michele Pirro", "BK8 Gresini Racing MotoGP")

        add_results(tracker, "Thailand GP", THAILAND_GP)
    finally:
        tracker.close()


if __name__ == "__main__":
    main()
