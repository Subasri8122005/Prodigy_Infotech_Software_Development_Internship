# Advanced Number Guessing Game

A Python-based Number Guessing Game developed as part of the Prodigy Infotech Software Development Internship.

## Project Overview

This project is an interactive command-line game where players try to guess a randomly generated secret number. The game continues until the player correctly guesses the number.

It provides difficulty levels, hints, score calculation, a leaderboard, and player performance statistics.

## Features

- Three difficulty levels: Easy, Medium, and Hard
- Random secret number generation
- Unlimited guessing attempts
- Too High and Too Low feedback
- Helpful hints after incorrect guesses
- Automatic attempt counting
- Score calculation based on difficulty and attempts
- Player name validation
- Leaderboard with JSON storage
- Player statistics dashboard
- Game history saved permanently
- Input validation and error handling
- Automated testing using Pytest

## Technologies Used

- Python
- JSON
- Random module
- Datetime module
- Pytest

## Difficulty Levels

| Level | Number Range | Attempts |
|---|---|---|
| Easy | 1–50 | Unlimited |
| Medium | 1–100 | Unlimited |
| Hard | 1–200 | Unlimited |

## Scoring System

The score is calculated based on the difficulty level and the number of attempts.

- Easy difficulty bonus: 100 points
- Medium difficulty bonus: 200 points
- Hard difficulty bonus: 300 points
- Additional points are awarded based on unused base attempts.

## Project Structure

```text
Task_02_Number_Guessing_Game/
│
├── main.py
├── game.py
├── score_manager.py
├── test_game.py
├── test_score_manager.py
├── scores.json
└── README.md
```

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the application:

```bash
py main.py
```

## Run Automated Tests

Install Pytest if necessary:

```bash
py -m pip install pytest
```

Run all tests:

```bash
py -m pytest -v
```

## Testing

The project includes automated tests for:

- Random number generation
- Score calculation
- Guess comparison
- Hint generation
- Invalid difficulty selection
- Unlimited guessing functionality
- Attempt counting
- Leaderboard management
- Player statistics

**Test Result: 18 tests passed.**

## Learning Outcomes

- Python functions and modular programming
- Conditional statements and loops
- Exception handling
- JSON file handling
- Random number generation
- Data sorting and statistics calculation
- Automated testing using Pytest

## Internship Details

**Organization:** Prodigy Infotech  
**Domain:** Software Development  
**Task:** Task 02 – Guessing Game

## Author

**Subasri S**

Software Development Intern – Prodigy Infotech

---

Developed as part of the Prodigy Infotech Software Development Internship.