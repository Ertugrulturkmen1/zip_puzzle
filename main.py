# Zip puzzle: drawing and input only. The rules are in logic.py.
import pygame

from levels import LEVELS
from logic import click_cell, is_solved

BOARD_SIZE = 560      # width and height of the board in pixels
TOP = 60              # height of the text area above the board
WAIT_TIME = 1500      # how long "Solved!" stays on screen (milliseconds)

# colors (red, green, blue): change these to change the look
BACKGROUND = (24, 28, 42)
CELL = (44, 50, 72)
VISITED = (64, 74, 120)
PATH = (110, 150, 255)
END = (255, 200, 60)        # ring around the end of the path
NUMBER = (250, 250, 250)
DARK = (24, 28, 42)
GREEN = (80, 220, 140)

RESTART_BUTTON = pygame.Rect(BOARD_SIZE - 130, 12, 115, 36)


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


def draw_button(screen, font):
    pygame.draw.rect(screen, VISITED, RESTART_BUTTON, border_radius=18)
    draw_text(screen, font, "Restart", NUMBER, RESTART_BUTTON.center)


def draw_board(screen, font, level, path):
    size = level["size"]
    cell_size = BOARD_SIZE // size

    # cells with rounded corners and a small gap between them
    for row in range(size):
        for col in range(size):
            square = (col * cell_size + 2, TOP + row * cell_size + 2,
                      cell_size - 4, cell_size - 4)
            color = CELL
            if (row, col) in path:
                color = VISITED
            pygame.draw.rect(screen, color, square, border_radius=10)

    # path line, with round corners
    line_width = cell_size // 4
    for i in range(1, len(path)):
        start = cell_center(path[i - 1], cell_size)
        end = cell_center(path[i], cell_size)
        pygame.draw.line(screen, PATH, start, end, line_width)
    for cell in path:
        pygame.draw.circle(screen, PATH, cell_center(cell, cell_size), line_width // 2)

    # show where the path ends
    if len(path) > 0:
        pygame.draw.circle(screen, END, cell_center(path[-1], cell_size), cell_size * 2 // 5, 4)

    # numbers: green after the path reaches them
    for cell, number in level["numbers"].items():
        center = cell_center(cell, cell_size)
        color = NUMBER
        if cell in path:
            color = GREEN
        pygame.draw.circle(screen, color, center, cell_size // 3)
        draw_text(screen, font, str(number), DARK, center)


def main():
    pygame.init()
    # SCALED fits the window to smaller screens, such as a phone
    screen = pygame.display.set_mode((BOARD_SIZE, TOP + BOARD_SIZE), pygame.SCALED)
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
            # restart with the R key or the button
            restart = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                restart = True
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if RESTART_BUTTON.collidepoint(event.pos):
                    restart = True

            if event.type == pygame.QUIT:
                running = False
            elif restart:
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
        screen.fill(BACKGROUND)
        size = level["size"]
        title = "Level " + str(level_index + 1) + " / " + str(len(LEVELS))
        draw_text(screen, font, title, NUMBER, (80, TOP // 2))
        filled = "Filled " + str(len(path)) + " / " + str(size * size)
        draw_text(screen, font, filled, PATH, (BOARD_SIZE // 2, TOP // 2))
        draw_board(screen, font, level, path)

        middle = (TOP + BOARD_SIZE) // 2
        if solved_time is not None:
            box = pygame.Rect(BOARD_SIZE // 2 - 130, middle - 50, 260, 100)
            pygame.draw.rect(screen, DARK, box, border_radius=20)
            draw_text(screen, big_font, "Solved!", GREEN, box.center)
        if finished:
            screen.fill(BACKGROUND)
            draw_text(screen, big_font, "Congratulations!", GREEN, (BOARD_SIZE // 2, middle - 30))
            draw_text(screen, font, "You finished all levels.", NUMBER, (BOARD_SIZE // 2, middle + 30))
        draw_button(screen, font)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
