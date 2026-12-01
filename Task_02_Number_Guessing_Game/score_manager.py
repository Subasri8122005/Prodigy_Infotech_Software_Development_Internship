
import json
from pathlib import Path
from datetime import datetime


SCORE_FILE = Path(__file__).with_name("scores.json")


def load_scores():
    """Load saved game scores."""

    if not SCORE_FILE.exists():
        return []

    try:
        with open(SCORE_FILE, "r", encoding="utf-8") as file:
            scores = json.load(file)

        return scores if isinstance(scores, list) else []

    except (json.JSONDecodeError, OSError):
        print("Warning: Unable to load saved scores.")
        return []


def save_scores(scores):
    """Save game scores permanently."""

    with open(SCORE_FILE, "w", encoding="utf-8") as file:
        json.dump(scores, file, indent=4)


def record_score(player_name, result):
    """Record a completed game."""

    scores = load_scores()

    record = {
        "player": player_name,
        "difficulty": result["difficulty"],
        "score": result["score"],
        "attempts": result["attempts"],
        "won": result["won"],
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    scores.append(record)
    save_scores(scores)

    return record


def get_high_scores(limit=5):
    """Get the top five scores."""

    scores = load_scores()

    return sorted(
        scores,
        key=lambda item: item.get("score", 0),
        reverse=True
    )[:limit]


def display_high_scores():
    """Display leaderboard."""

    scores = get_high_scores()

    print("\n" + "=" * 65)
    print("                    LEADERBOARD")
    print("=" * 65)

    if not scores:
        print("No scores available yet.")
        return

    print(
        f"{'Rank':<8}{'Player':<15}"
        f"{'Difficulty':<15}{'Score':<10}{'Result':<10}"
    )

    print("-" * 65)

    for rank, record in enumerate(scores, start=1):
        result = "Won" if record["won"] else "Lost"

        print(
            f"{rank:<8}"
            f"{record['player']:<15}"
            f"{record['difficulty']:<15}"
            f"{record['score']:<10}"
            f"{result:<10}"
        )

    print("=" * 65)


def get_player_statistics(player_name):
    """Calculate statistics for a specific player."""

    scores = load_scores()

    player_games = [
        game for game in scores
        if game["player"].lower() == player_name.lower()
    ]

    total_games = len(player_games)

    wins = sum(1 for game in player_games if game["won"])
    losses = total_games - wins

    total_score = sum(game["score"] for game in player_games)

    best_score = max(
        (game["score"] for game in player_games),
        default=0
    )

    win_percentage = (
        (wins / total_games) * 100
        if total_games > 0 else 0
    )

    return {
        "total_games": total_games,
        "wins": wins,
        "losses": losses,
        "total_score": total_score,
        "best_score": best_score,
        "win_percentage": round(win_percentage, 2)
    }


def display_player_statistics():
    """Display player statistics dashboard."""

    player_name = input("\nEnter player name: ").strip()

    if not player_name:
        print("Player name cannot be empty.")
        return

    stats = get_player_statistics(player_name)

    print("\n" + "=" * 50)
    print("          PLAYER STATISTICS DASHBOARD")
    print("=" * 50)

    print(f"Player Name      : {player_name}")
    print(f"Total Games      : {stats['total_games']}")
    print(f"Total Wins       : {stats['wins']}")
    print(f"Total Losses     : {stats['losses']}")
    print(f"Total Score      : {stats['total_score']}")
    print(f"Best Score       : {stats['best_score']}")
    print(f"Win Percentage   : {stats['win_percentage']}%")

    print("=" * 50)
