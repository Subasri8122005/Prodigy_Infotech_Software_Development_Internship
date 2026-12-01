
from game import play_game
from score_manager import (
    record_score,
    display_high_scores,
    display_player_statistics
)


def display_banner():
    print("\n" + "=" * 50)
    print("       ADVANCED NUMBER GUESSING GAME")
    print("              PRODIGY INFOTECH")
    print("=" * 50)


def display_menu():
    print("\nMAIN MENU")
    print("-" * 50)
    print("1. Start New Game")
    print("2. View Leaderboard")
    print("3. Player Statistics")
    print("4. Exit")
    print("-" * 50)


def get_player_name():
    """Get and validate player name."""

    while True:
        name = input("\nEnter your player name: ").strip()

        if not name:
            print("Player name cannot be empty.")
        elif len(name) > 20:
            print("Name must be 20 characters or fewer.")
        elif not all(char.isalnum() or char in " _-" for char in name):
            print("Use only letters, numbers, spaces, _ or -.")
        else:
            return name


def select_difficulty():
    """Allow the player to choose difficulty."""

    print("\nSELECT DIFFICULTY")
    print("1. Easy   (1-50, Unlimited attempts)")
    print("2. Medium (1-100, Unlimited attempts)")
    print("3. Hard   (1-200, Unlimited attempts)")

    while True:
        choice = input("\nChoose difficulty (1-3): ").strip()

        if choice in ["1", "2", "3"]:
            return choice

        print("Invalid selection. Please choose 1, 2 or 3.")


def start_new_game():
    """Start a new game session."""

    player_name = get_player_name()
    difficulty = select_difficulty()

    result = play_game(difficulty)

    try:
        record_score(player_name, result)
        print("\nGame result saved successfully!")
    except OSError:
        print("\nWarning: Unable to save game result.")


def main():
    display_banner()
    print("Welcome to the Number Guessing Challenge!")

    while True:
        display_menu()

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            start_new_game()

        elif choice == "2":
            display_high_scores()

        elif choice == "3":
            display_player_statistics()

        elif choice == "4":
            print("\nThank you for playing!")
            print("Keep learning and keep improving!")
            break

        else:
            print("Invalid choice! Please select 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()