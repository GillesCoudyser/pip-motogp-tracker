import csv


def write_standings(path, standings):
    """Write the Grand Prix standings to a CSV file."""
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Position", "Rider", "Team", "Points"])
        for position, (name, team, points) in enumerate(standings, start=1):
            writer.writerow([position, name, team, points])
