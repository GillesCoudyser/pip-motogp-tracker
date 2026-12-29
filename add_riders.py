import sqlite3

from main import HERE, load_settings
from motogp_tracker.database import MotoGPTracker


RIDERS = [
    ("Marco Bezzecchi", "Aprilia Racing"),
    ("Jorge Martín", "Aprilia Racing"),
    ("Fabio Quartararo", "Monster Energy Yamaha MotoGP Team"),
    ("Álex Rins", "Monster Energy Yamaha MotoGP Team"),
    ("Francesco Bagnaia", "Ducati Lenovo Team"),
    ("Marc Márquez", "Ducati Lenovo Team"),
    ("Álex Márquez", "BK8 Gresini Racing MotoGP"),
    ("Fermín Aldeguer", "BK8 Gresini Racing MotoGP"),
    ("Fabio Di Giannantonio", "Pertamina Enduro VR46 Racing Team"),
    ("Franco Morbidelli", "Pertamina Enduro VR46 Racing Team"),
    ("Pedro Acosta", "Red Bull KTM Factory Racing"),
    ("Brad Binder", "Red Bull KTM Factory Racing"),
    ("Enea Bastianini", "Red Bull KTM Tech3"),
    ("Maverick Viñales", "Red Bull KTM Tech3"),
    ("Joan Mir", "Honda HRC Castrol"),
    ("Luca Marini", "Honda HRC Castrol"),
    ("Johann Zarco", "Castrol Honda LCR"),
    ("Diogo Moreira", "Pro Honda LCR"),
    ("Raúl Fernández", "Trackhouse MotoGP Team"),
    ("Ai Ogura", "Trackhouse MotoGP Team"),
    ("Jack Miller", "Prima Pramac Yamaha MotoGP"),
    ("Toprak Razgatlıoğlu", "Prima Pramac Yamaha MotoGP")
]


def main():
    settings = load_settings()
    tracker = MotoGPTracker(sqlite3.connect(HERE / settings["database"]))
    try:
        if tracker.has_riders():
            print("The rider table already contains data. No riders added.")
            return

        for name, team in RIDERS:
            tracker.add_rider(name, team)
        print(f"Added {len(RIDERS)} riders for the 2026 season.")
    finally:
        tracker.close()


if __name__ == "__main__":
    main()
