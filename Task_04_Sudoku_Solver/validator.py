
def is_valid_grid(grid):
    """Check whether the Sudoku grid has valid dimensions and values."""

    if not isinstance(grid, list) or len(grid) != 9:
        return False

    for row in grid:
        if not isinstance(row, list) or len(row) != 9:
            return False

        for value in row:
            if not isinstance(value, int) or isinstance(value, bool):
                return False
            if value < 0 or value > 9:
                return False

    return True


def is_valid_placement(grid, row, col, num):
    """Check whether a number can be placed in a cell."""

    if not (0 <= row < 9 and 0 <= col < 9):
        return False

    if not (1 <= num <= 9):
        return False

    # Check row
    if num in grid[row]:
        return False

    # Check column
    for i in range(9):
        if grid[i][col] == num:
            return False

    # Check 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3

    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] == num:
                return False

    return True


def has_valid_initial_grid(grid):
    """Check whether the initial Sudoku contains duplicate values."""

    if not is_valid_grid(grid):
        return False

    for row in range(9):
        for col in range(9):
            num = grid[row][col]

            if num != 0:
                grid[row][col] = 0
                valid = is_valid_placement(grid, row, col, num)
                grid[row][col] = num

                if not valid:
                    return False

    return True
