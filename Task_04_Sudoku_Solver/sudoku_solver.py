
from validator import is_valid_placement, has_valid_initial_grid


def find_empty_cell(grid):
    """Find the next empty cell represented by 0."""

    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                return row, col

    return None


def solve_sudoku(grid):
    """Solve Sudoku using the backtracking algorithm."""

    if not has_valid_initial_grid(grid):
        return False

    def backtrack():
        empty_cell = find_empty_cell(grid)

        # No empty cells means the puzzle is solved
        if empty_cell is None:
            return True

        row, col = empty_cell

        # Try numbers from 1 to 9
        for num in range(1, 10):

            if is_valid_placement(grid, row, col, num):
                grid[row][col] = num

                # Recursively solve the remaining cells
                if backtrack():
                    return True

                # Backtrack: undo the incorrect placement
                grid[row][col] = 0

        return False

    return backtrack()
