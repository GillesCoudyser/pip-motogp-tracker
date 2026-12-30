def show_menu():
    print("\nMotoGP Results Tracker")
    print("1. Show Grand Prix standings")
    print("2. Show all riders")
    print("0. Exit")


def show_standings(tracker):
    standings = tracker.get_standings()
    print("\nGrand Prix standings")
    if not standings:
        print("No race results yet.")
        return

    for name, team, points in standings:
        print(f"{name} - {team} - {points} points")


def show_riders(tracker):
    riders = tracker.get_all_riders()
    print("\nAll riders")
    if not riders:
        print("No riders yet.")
        return

    for rider_id, name, team in riders:
        print(f"{rider_id} - {name} - {team}")


def run(tracker):
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_standings(tracker)
        elif choice == "2":
            show_riders(tracker)
        elif choice == "0":
            break
        else:
            print("Invalid option. Try again.")
