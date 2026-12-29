def show_menu():
    print("\nMotoGP Results Tracker")
    print("1. Show Grand Prix standings")
    print("0. Exit")


def show_standings(tracker):
    standings = tracker.get_standings()
    print("\nGrand Prix standings")
    if not standings:
        print("No race results yet.")
        return

    for name, team, points in standings:
        print(f"{name} - {team} - {points} points")


def run(tracker):
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_standings(tracker)
        elif choice == "0":
            break
        else:
            print("Invalid option. Try again.")
