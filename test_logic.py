from logic import is_adjacent, can_move, is_solved, click_cell
from levels import LEVELS

# A small 3x3 level used only for testing
#   1 . .
#   . . 2
#   . . 3
LEVEL = {"size": 3, "numbers": {(0, 0): 1, (1, 2): 2, (2, 2): 3}}
SOLUTION = [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1),
            (0, 1), (0, 2), (1, 2), (2, 2)]

# is_adjacent
assert is_adjacent((0, 0), (0, 1)) == True
assert is_adjacent((1, 1), (0, 1)) == True
assert is_adjacent((0, 0), (1, 1)) == False   # diagonal
assert is_adjacent((0, 0), (0, 2)) == False   # too far
assert is_adjacent((0, 0), (0, 0)) == False   # same cell

# can_move
assert can_move([], (0, 0), LEVEL) == True                  # start on 1
assert can_move([(0, 0)], (0, 1), LEVEL) == True            # normal step
assert can_move([], (0, 1), LEVEL) == False                 # wrong start
assert can_move([(0, 0)], (1, 1), LEVEL) == False           # diagonal
assert can_move([(0, 0), (0, 1)], (0, 0), LEVEL) == False   # already used
assert can_move([(0, 0)], (-1, 0), LEVEL) == False          # outside grid
assert can_move(SOLUTION[:6], (1, 1), LEVEL) == False       # not adjacent / used
assert can_move([(0, 0), (1, 0), (2, 0), (2, 1)], (2, 2), LEVEL) == False  # 3 before 2
# reaching 3 (k) is allowed, but nothing can come after it
to_three = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
assert can_move(to_three[:4], (2, 2), LEVEL) == True
assert can_move(to_three, (2, 1), LEVEL) == False

# is_solved
assert is_solved(SOLUTION, LEVEL) == True
assert is_solved([], LEVEL) == False
assert is_solved(SOLUTION[:-1], LEVEL) == False               # one cell empty
assert is_solved(list(reversed(SOLUTION)), LEVEL) == False    # starts on 3

# click_cell: add a step, then undo it
path = []
click_cell(path, (0, 0), LEVEL)
click_cell(path, (0, 1), LEVEL)
assert path == [(0, 0), (0, 1)]
click_cell(path, (0, 0), LEVEL)
assert path == [(0, 0)]

# every level: replay its solution with can_move, then check is_solved
assert len(LEVELS) >= 10
for level in LEVELS:
    path = []
    for cell in level["solution"]:
        assert can_move(path, cell, level) == True
        path.append(cell)
    assert is_solved(path, level) == True

print("All tests passed.")
