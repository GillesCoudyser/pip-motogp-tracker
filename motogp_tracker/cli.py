from motogp_tracker.models import RiderNotFoundError


def show_menu():
    print("\nMotoGP Results Tracker")
    print("1. Show Grand Prix standings")
    print("2. Show all riders")
    print("3. Show results for a rider")
    print("4. Show results for a Grand Prix")
    print("5. Add a rider")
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


def show_rider_results(tracker):
    try:
        rider_id = int(input("Enter rider ID: "))
        rider = tracker.get_rider(rider_id)
    except (ValueError, OverflowError):
        print("Enter a valid whole number for the rider ID.")
        return
    except RiderNotFoundError as error:
        print(error)
        return

    print(f"\nResults for {rider.name}")
    results = tracker.get_race_results(rider_id)
    if not results:
        print("No race results yet.")
        return

    for grand_prix, position, points in results:
        print(f"{grand_prix} - Position: {position} - Points: {points}")


def show_grand_prix_results(tracker):
    grand_prix = input("Enter Grand Prix (e.g. Thailand GP): ").strip()
    results = tracker.get_grand_prix_results(grand_prix)
    if not results:
        print("No results found for that Grand Prix.")
        return

    print(f"\nResults for {grand_prix}")
    for name, position, points in results:
        print(f"{position} - {name} - {points} points")


def add_rider(tracker):
    name = input("Enter rider name: ").strip()
    if not name:
        print("Rider name cannot be empty.")
        return

    for rider_id, rider_name, team in tracker.get_all_riders():
        if name.casefold() == rider_name.casefold():
            print(f"{rider_name} already exists with ID {rider_id}.")
            return

    team = input("Enter team: ").strip()
    if not team:
        print("Team cannot be empty.")
        return

    rider = tracker.add_rider(name, team)
    print(f"Added {rider.name} with ID {rider.id}.")


def run(tracker):
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_standings(tracker)
        elif choice == "2":
            show_riders(tracker)
        elif choice == "3":
            show_rider_results(tracker)
        elif choice == "4":
            show_grand_prix_results(tracker)
        elif choice == "5":
            add_rider(tracker)
        elif choice == "0":
            break
        else:
            print("Invalid option. Try again.")
