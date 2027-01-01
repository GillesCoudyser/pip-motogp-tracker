import csv

from motogp_tracker.reports import write_standings


def test_write_standings(tmp_path):
    path = tmp_path / "standings.csv"
    standings = [("Marco Bezzecchi", "Aprilia Racing", 25),
                 ("Marc Márquez", "Ducati, Team A", 0)]

    write_standings(path, standings)

    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))
    assert rows == [
        ["Position", "Rider", "Team", "Points"],
        ["1", "Marco Bezzecchi", "Aprilia Racing", "25"],
        ["2", "Marc Márquez", "Ducati, Team A", "0"]
    ]
