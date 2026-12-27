# Zip Puzzle

A bonus project for EE 103 Introduction to Programming, written in Python with pygame.

## Rules
- Draw one continuous path that starts at 1, visits the numbers in order and ends at the last number.
- The path moves only up, down, left or right.
- The path must fill every cell exactly once.

## Install and run
Use Python 3.12 or 3.13.

    pip install -r requirements.txt
    python main.py

On Python 3.14, pygame 2.6.1 may not install. In that case use `pip install pygame-ce`
(a compatible version that is also imported as `pygame`).

## Controls
- Click or drag with the left mouse button to extend the path.
- Move back onto the previous cell to undo one step.
- Press R or the Restart button to restart the level.

## Run the tests
    python test_logic.py

## Files
- `main.py`: drawing and input (pygame)
- `logic.py`: game rules (no pygame)
- `levels.py`: 10 levels, each with one solution
- `test_logic.py`: tests for the rules and all levels

## AI tool used
Claude (Claude Sonnet 5.6, by Anthropic), used in the Claude chat app. Claude wrote
the code, tests and README, and generated the level layouts with a random-path script.

Example prompts (excerpts from my project prompt):
1. "Build a Zip (Numberlink) puzzle game in Python with pygame."
2. "Game logic must be completely separate from pygame."
3. "Every level must be solvable. Store each level in levels.py together with one solution path."
