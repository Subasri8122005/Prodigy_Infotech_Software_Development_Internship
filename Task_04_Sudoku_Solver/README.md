# Smart Sudoku Solver

**Prodigy Infotech – Software Development Internship**

## Project Overview

Smart Sudoku Solver is a Python-based application that solves 9×9 Sudoku puzzles using the Backtracking Algorithm. It accepts an unsolved Sudoku grid from the user, validates the puzzle, and displays the completed solution.

## Features

- Accepts a 9×9 Sudoku puzzle from the user
- Uses `0` to represent empty cells
- Validates grid dimensions and values
- Detects duplicate numbers in rows, columns, and 3×3 boxes
- Solves puzzles using the Backtracking Algorithm
- Displays the completed Sudoku grid in a formatted layout
- Detects puzzles with no possible solution
- Includes automated unit tests using Pytest

## Technologies Used

- Python
- Backtracking Algorithm
- Pytest

## Project Structure

```text
Task_04_Sudoku_Solver/
│
├── main.py
├── sudoku_solver.py
├── validator.py
├── test_sudoku.py
└── README.md
```

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
py main.py
```

4. Enter 9 numbers for each row.
5. Use `0` for empty cells.
6. The program displays the solved Sudoku grid.

## Run Tests

Install Pytest if required:

```bash
py -m pip install pytest
```

Run the test suite:

```bash
py -m pytest -v
```

## Algorithm

The project uses the Backtracking Algorithm:

1. Find an empty cell.
2. Try numbers from 1 to 9.
3. Check whether the number follows Sudoku rules.
4. If valid, place the number and continue recursively.
5. If no number works, undo the previous placement and try another number.
6. Continue until the puzzle is solved or no solution exists.

## Author

**Subasri S**

Software Development Intern – Prodigy Infotech