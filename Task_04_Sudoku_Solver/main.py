
from sudoku_solver import solve_sudoku
from validator import has_valid_initial_grid


def display_grid(grid):
    """Display Sudoku grid in a formatted 9x9 layout."""

    print("\n" + "=" * 37)

    for row in range(9):
        if row % 3 == 0 and row != 0:
            print("-" * 37)

        row_values = []

        for col in range(9):
            if col % 3 == 0 and col != 0:
                row_values.append("|")

            value = grid[row][col]
            row_values.append(str(value) if value != 0 else ".")

        print("  ".join(row_values))

    print("=" * 37)


def get_sudoku_input():
    """Get a 9x9 Sudoku puzzle from the user."""

    print("\nEnter your Sudoku puzzle.")
    print("Enter 9 numbers per row.")
    print("Use 0 for empty cells.")

    grid = []

    for row in range(9):
        while True:
            try:
                values = input(f"Row {row + 1}: ").split()

                if len(values) == 1 and len(values[0]) == 9:
                    values = list(values[0])

                if len(values) != 9:
                    print("Please enter exactly 9 numbers.")
                    continue

                if not all(value.isdigit() and len(value) == 1 for value in values):
                    print("Only single digits from 0 to 9 are allowed.")
                    continue

                grid.append([int(value) for value in values])
                break

            except ValueError:
                print("Invalid input. Try again.")

    return grid


def main():
    print("\n" + "=" * 45)
    print("          SMART SUDOKU SOLVER")
    print("             PRODIGY INFOTECH")
    print("=" * 45)

    puzzle = get_sudoku_input()

    print("\nORIGINAL SUDOKU PUZZLE")
    display_grid(puzzle)

    if not has_valid_initial_grid(puzzle):
        print("\nInvalid Sudoku puzzle!")
        print("Duplicate or invalid numbers detected.")
        return

    print("\nSolving Sudoku using Backtracking Algorithm...")

    if solve_sudoku(puzzle):
        print("\n" + "*" * 45)
        print("       SUDOKU SOLVED SUCCESSFULLY!")
        print("*" * 45)

        print("\nCOMPLETED SUDOKU GRID")
        display_grid(puzzle)

    else:
        print("\nNo solution exists for this Sudoku puzzle.")


if __name__ == "__main__":
    main()
