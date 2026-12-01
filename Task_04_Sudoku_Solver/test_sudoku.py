
import pytest
from sudoku_solver import solve_sudoku, find_empty_cell
from validator import (
    is_valid_grid,
    is_valid_placement,
    has_valid_initial_grid
)


@pytest.fixture
def sample_grid():
    return [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]


def test_valid_grid(sample_grid):
    assert is_valid_grid(sample_grid)


def test_invalid_grid_dimensions():
    assert not is_valid_grid([[0, 0], [0, 0]])


def test_invalid_grid_value():
    grid = [[0] * 9 for _ in range(9)]
    grid[0][0] = 10
    assert not is_valid_grid(grid)


def test_valid_initial_grid(sample_grid):
    assert has_valid_initial_grid(sample_grid)


def test_duplicate_in_row():
    grid = [[0] * 9 for _ in range(9)]
    grid[0][0] = 5
    grid[0][1] = 5
    assert not has_valid_initial_grid(grid)


def test_duplicate_in_column():
    grid = [[0] * 9 for _ in range(9)]
    grid[0][0] = 5
    grid[1][0] = 5
    assert not has_valid_initial_grid(grid)


def test_duplicate_in_box():
    grid = [[0] * 9 for _ in range(9)]
    grid[0][0] = 5
    grid[1][1] = 5
    assert not has_valid_initial_grid(grid)


def test_valid_placement():
    grid = [[0] * 9 for _ in range(9)]
    assert is_valid_placement(grid, 0, 0, 5)


def test_invalid_placement():
    grid = [[0] * 9 for _ in range(9)]
    grid[0][1] = 5
    assert not is_valid_placement(grid, 0, 0, 5)


def test_find_empty_cell(sample_grid):
    assert find_empty_cell(sample_grid) == (0, 2)


def test_solve_sudoku(sample_grid):
    assert solve_sudoku(sample_grid)
    assert all(0 not in row for row in sample_grid)



def test_unsolvable_sudoku():
    grid = [
        [1, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]

    assert has_valid_initial_grid(grid)
    assert not solve_sudoku(grid)
