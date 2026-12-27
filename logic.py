# Game rules for the Zip puzzle. This file does not use pygame.
# A cell is (row, col). A path is a list of cells.
# A level is a dictionary: {"size": 4, "numbers": {(0, 0): 1, ...}}


def is_adjacent(a, b):
    """Return True if cells a and b are next to each other."""
    row_difference = abs(a[0] - b[0])
    column_difference = abs(a[1] - b[1])
    return row_difference + column_difference == 1


def can_move(path, cell, level):
    """Return True if the path can be extended to cell."""
    size = level["size"]
    numbers = level["numbers"]
    row = cell[0]
    col = cell[1]

    # The cell must be inside the grid
    if row < 0 or row >= size or col < 0 or col >= size:
        return False

    # An empty path can only start on number 1
    if len(path) == 0:
        return numbers.get(cell) == 1

    # A cell cannot be used twice
    if cell in path:
        return False

    # The cell must be next to the end of the path
    last_cell = path[-1]
    if not is_adjacent(last_cell, cell):
        return False

    # The path cannot continue after the last number (k)
    k = len(numbers)
    if numbers.get(last_cell) == k:
        return False

    # Numbers must be reached in order
    if cell in numbers:
        count = 0
        for visited in path:
            if visited in numbers:
                count = count + 1
        if numbers[cell] != count + 1:
            return False

    return True


def is_solved(path, level):
    """Return True if the path solves the level."""
    size = level["size"]

    # Every cell must be filled
    if len(path) != size * size:
        return False

    # Replay the path from the start and check every step
    checked_path = []
    for cell in path:
        if not can_move(checked_path, cell, level):
            return False
        checked_path.append(cell)

    # All cells are filled and nothing can follow k, so the path ends at k
    return True


def click_cell(path, cell, level):
    """Change the path when the player clicks or drags onto a cell."""
    if len(path) >= 2 and cell == path[-2]:
        path.pop()  # moving back one cell undoes the last step
    elif can_move(path, cell, level):
        path.append(cell)
