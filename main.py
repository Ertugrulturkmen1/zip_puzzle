# Zip puzzle: drawing and input only. The rules are in logic.py.
import pygame

from levels import LEVELS
from logic import click_cell, is_solved

BOARD_SIZE = 560      # width and height of the board in pixels
TOP = 60              # height of the text area above the board
WAIT_TIME = 1500      # how long "Solved!" stays on screen (milliseconds)

WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
GRAY = (180, 180, 180)
LIGHT_BLUE = (200, 225, 255)
BLUE = (40, 110, 220)
GREEN = (20, 140, 60)


def cell_center(cell, cell_size):
    """Return the pixel position of the middle of a cell."""
    row, col = cell
    x = col * cell_size + cell_size // 2
    y = TOP + row * cell_size + cell_size // 2
    return (x, y)


def cell_at(position, size):
    """Return the cell under the mouse, or None if the mouse is above the board."""
    x, y = position
    cell_size = BOARD_SIZE // size
    if y < TOP:
        return None
    return ((y - TOP) // cell_size, x // cell_size)


def draw_text(screen, font, text, color, center):
    image = font.render(text, True, color)
    screen.blit(image, image.get_rect(center=center))


def draw_board(screen, font, level, path):
    size = level["size"]
    cell_size = BOARD_SIZE // size

    # cells
    for row in range(size):
        for col in range(size):
            square = (col * cell_size, TOP + row * cell_size, cell_size, cell_size)
            if (row, col) in path:
                pygame.draw.rect(screen, LIGHT_BLUE, square)
            pygame.draw.rect(screen, GRAY, square, 1)

    # path line, with round corners
    line_width = cell_size // 4
    for i in range(1, len(path)):
        start = cell_center(path[i - 1], cell_size)
        end = cell_center(path[i], cell_size)
        pygame.draw.line(screen, BLUE, start, end, line_width)
    for cell in path:
        pygame.draw.circle(screen, BLUE, cell_center(cell, cell_size), line_width // 2)

    # numbers
    for cell, number in level["numbers"].items():
        center = cell_center(cell, cell_size)
        pygame.draw.circle(screen, BLACK, center, cell_size // 3)
        draw_text(screen, font, str(number), WHITE, center)


def main():
    pygame.init()
    screen = pygame.display.set_mode((BOARD_SIZE, TOP + BOARD_SIZE))
    pygame.display.set_caption("Zip Puzzle - EE 103")
    font = pygame.font.Font(None, 36)
    big_font = pygame.font.Font(None, 80)
    clock = pygame.time.Clock()

    level_index = 0
    path = []
    solved_time = None    # the moment the level was solved
    finished = False      # True after the last level
    running = True

    while running:
        level = LEVELS[level_index]

        # input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                path = []
                solved_time = None
                finished = False
            elif solved_time is None and not finished:
                position = None
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    position = event.pos
                elif event.type == pygame.MOUSEMOTION and event.buttons[0]:
                    position = event.pos   # dragging with the left button

                if position is not None:
                    cell = cell_at(position, level["size"])
                    if cell is not None:
                        click_cell(path, cell, level)
                        if is_solved(path, level):
                            solved_time = pygame.time.get_ticks()

        # go to the next level after a short wait
        if solved_time is not None and pygame.time.get_ticks() - solved_time >= WAIT_TIME:
            solved_time = None
            if level_index < len(LEVELS) - 1:
                level_index = level_index + 1
                path = []
            else:
                finished = True

        # drawing
        level = LEVELS[level_index]
        screen.fill(WHITE)
        title = "Level " + str(level_index + 1) + " / " + str(len(LEVELS)) + "     R: restart"
        draw_text(screen, font, title, BLACK, (BOARD_SIZE // 2, TOP // 2))
        draw_board(screen, font, level, path)

        if solved_time is not None:
            draw_text(screen, big_font, "Solved!", GREEN, (BOARD_SIZE // 2, TOP + BOARD_SIZE // 2))
        if finished:
            screen.fill(WHITE)
            middle = (TOP + BOARD_SIZE) // 2
            draw_text(screen, big_font, "Congratulations!", GREEN, (BOARD_SIZE // 2, middle - 30))
            draw_text(screen, font, "You finished all levels.", BLACK, (BOARD_SIZE // 2, middle + 30))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
