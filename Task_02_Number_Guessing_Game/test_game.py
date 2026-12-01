
import pytest

from game import (
    calculate_score,
    generate_secret_number,
    check_guess,
    get_hint,
    play_game
)


def test_generate_secret_number():
    number = generate_secret_number(1, 50)
    assert 1 <= number <= 50


def test_calculate_score_easy():
    score = calculate_score(10, 1, "Easy")
    assert score == 1000



def test_calculate_score_medium():
    score = calculate_score(7, 2, "Medium")
    assert score == 700


def test_calculate_score_hard():
    score = calculate_score(5, 3, "Hard")
    assert score == 500


def test_check_guess_low():
    assert check_guess(10, 50) == "low"


def test_check_guess_high():
    assert check_guess(80, 50) == "high"


def test_check_guess_correct():
    assert check_guess(50, 50) == "correct"


def test_get_hint_very_close():
    assert "Very close" in get_hint(50, 47)


def test_get_hint_close():
    assert "Close" in get_hint(50, 40)


def test_get_hint_far():
    assert "Far away" in get_hint(50, 20)


def test_invalid_difficulty():
    with pytest.raises(ValueError):
        play_game("5")

import game


def test_game_continues_until_correct_guess(monkeypatch):
    guesses = iter(["5", "25", "22"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(guesses)
    )

    monkeypatch.setattr(
        game,
        "generate_secret_number",
        lambda min_number, max_number: 22
    )

    result = game.play_game("2")

    assert result["won"] is True
    assert result["attempts"] == 3
    assert result["difficulty"] == "Medium"


def test_invalid_guesses_do_not_count(monkeypatch):
    guesses = iter(["abc", "0", "22"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(guesses)
    )

    monkeypatch.setattr(
        game,
        "generate_secret_number",
        lambda min_number, max_number: 22
    )

    result = game.play_game("1")

    assert result["won"] is True
    assert result["attempts"] == 1
