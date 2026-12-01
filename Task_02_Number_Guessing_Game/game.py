
import random

DIFFICULTY_LEVELS = {
    "1": {
        "name": "Easy",
        "min_number": 1,
        "max_number": 50,
        "score_base_attempts": 10
    },
    "2": {
        "name": "Medium",
        "min_number": 1,
        "max_number": 100,
        "score_base_attempts": 7
    },
    "3": {
        "name": "Hard",
        "min_number": 1,
        "max_number": 200,
        "score_base_attempts": 5
    }
}


def calculate_score(max_attempts, attempts_used, difficulty):
    difficulty_bonus = {
        "Easy": 1,
        "Medium": 2,
        "Hard": 3
    }

    remaining_attempts = max(0, max_attempts - attempts_used)
    score = remaining_attempts * 100 + difficulty_bonus[difficulty] * 100

    return score


def generate_secret_number(min_number, max_number):
    return random.randint(min_number, max_number)


def check_guess(guess, secret_number):
    if guess < secret_number:
        return "low"
    elif guess > secret_number:
        return "high"
    return "correct"


def get_hint(secret_number, guess):
    difference = abs(secret_number - guess)

    if difference <= 5:
        return "Very close! 🔥"
    elif difference <= 15:
        return "Close! Keep trying."
    return "Far away! Try another number."


def play_game(difficulty_choice):
    if difficulty_choice not in DIFFICULTY_LEVELS:
        raise ValueError("Invalid difficulty selection.")

    settings = DIFFICULTY_LEVELS[difficulty_choice]

    secret_number = generate_secret_number(
        settings["min_number"],
        settings["max_number"]
    )

    attempts_used = 0

    print("\n" + "=" * 45)
    print(f"        {settings['name'].upper()} MODE")
    print("=" * 45)

    print(
        f"Guess a number between "
        f"{settings['min_number']} and {settings['max_number']}."
    )
    print("Keep guessing until you find the correct number!")

    while True:
        try:
            guess = int(input("\nEnter your guess: "))

            if not settings["min_number"] <= guess <= settings["max_number"]:
                print(
                    f"Please enter a number between "
                    f"{settings['min_number']} and {settings['max_number']}."
                )
                continue

            attempts_used += 1

            result = check_guess(guess, secret_number)

            if result == "correct":
                score = calculate_score(
                    settings["score_base_attempts"],
                    attempts_used,
                    settings["name"]
                )

                print("\n" + "*" * 45)
                print("       CONGRATULATIONS! YOU WON!")
                print("*" * 45)
                print(f"Correct number: {secret_number}")
                print(f"Total attempts: {attempts_used}")
                print(f"Your score: {score}")

                return {
                    "won": True,
                    "score": score,
                    "attempts": attempts_used,
                    "difficulty": settings["name"]
                }

            elif result == "low":
                print("Too low! Try a higher number.")
            else:
                print("Too high! Try a lower number.")

            print(get_hint(secret_number, guess))

        except ValueError:
            print("Invalid input! Please enter a whole number.")
