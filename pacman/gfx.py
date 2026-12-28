from enum import Enum

import pygame

from pacman.sprites import COLORS, make_pictures

Color = tuple[int, int, int]

WINDOW_SIZE = 800
DEFAULT_CELL_SIZE = 48  # until a maze asks for another size
PICTURE_SIZE = 14  # width of a character, in letters
PANEL_SIZE = (400, 280)
BANNER_SIZE = (280, 90)

BLACK: Color = (0, 0, 0)
WHITE: Color = (255, 255, 255)
YELLOW: Color = (255, 255, 0)
BLUE: Color = (33, 33, 255)
PEACH: Color = (255, 184, 151)


class Key(Enum):
    """The special keys the game uses, whatever the graphics library."""

    UP = "up"
    RIGHT = "right"
    DOWN = "down"
    LEFT = "left"
    ENTER = "enter"
    ESCAPE = "escape"
    BACKSPACE = "backspace"


# A key press is a special key, or the character that was typed.
Press = Key | str

SPECIAL_KEYS = {
    pygame.K_UP: Key.UP,
    pygame.K_RIGHT: Key.RIGHT,
    pygame.K_DOWN: Key.DOWN,
    pygame.K_LEFT: Key.LEFT,
    pygame.K_RETURN: Key.ENTER,
    pygame.K_KP_ENTER: Key.ENTER,
    pygame.K_ESCAPE: Key.ESCAPE,
    pygame.K_BACKSPACE: Key.BACKSPACE,
}


class Gfx:
    """The window, the images, the text and the keys."""

    def __init__(self) -> None:
        """Open the window and make the images."""
        pygame.init()
        self._window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
        self._clock = pygame.time.Clock()
        self._panel = self._make_image(*PANEL_SIZE, BLACK)
        self._banner = self._make_image(*BANNER_SIZE, BLACK)
        self._fonts: dict[int, pygame.font.Font] = {}
        self._cell_size = 0  # no image yet
        self.set_cell_size(DEFAULT_CELL_SIZE)

    def set_cell_size(self, cell_size: int) -> None:
        """Make every image again, if the size of the cells has changed."""
        if cell_size == self._cell_size:
            return
        self._cell_size = cell_size
        self._wall_size = max(2, cell_size // 12)
        self._dot_size = max(2, cell_size // 9)

        pixel = max(1, (cell_size - self._wall_size) // PICTURE_SIZE)
        self._pictures = {
            name: self._make_picture(picture, pixel)
            for name, picture in make_pictures().items()
        }
        self._dot = self._make_image(self._dot_size, self._dot_size, PEACH)
        wall_length = cell_size + self._wall_size
        self._wall_flat = self._make_image(wall_length, self._wall_size, BLUE)
        self._wall_tall = self._make_image(self._wall_size, wall_length, BLUE)

    def _make_image(
        self, width: int, height: int, color: Color
    ) -> pygame.Surface:
        """Return an image filled with one color."""
        image = pygame.Surface((width, height))
        for y in range(height):
            for x in range(width):
                image.set_at((x, y), color)
        return image

    def _make_picture(self, picture: str, pixel: int) -> pygame.Surface:
        """Turn letters into an image. Each letter is a square of pixels."""
        rows = picture.split()
        size = (len(rows[0]) * pixel, len(rows) * pixel)
        image = pygame.Surface(size, pygame.SRCALPHA)  # starts transparent
        for y in range(size[1]):
            for x in range(size[0]):
                letter = rows[y // pixel][x // pixel]
                if letter != ".":
                    image.set_at((x, y), COLORS[letter])
        return image

    def read_input(self) -> tuple[bool, list[Press]]:
        """Return whether the X was clicked, and the keys pressed."""
        wants_quit = False
        pressed: list[Press] = []
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                wants_quit = True
            elif event.type == pygame.KEYDOWN:
                if event.key in SPECIAL_KEYS:
                    pressed.append(SPECIAL_KEYS[event.key])
                elif event.unicode.isprintable() and event.unicode:
                    pressed.append(event.unicode)
        return wants_quit, pressed

    def clear(self, color: Color) -> None:
        """Fill the whole window with one color."""
        self._window.fill(color)

    def draw_text(
        self, text: str, center_x: int, center_y: int, size: int, color: Color
    ) -> None:
        """Draw one line of text around a central point."""
        if size not in self._fonts:
            self._fonts[size] = pygame.font.Font(None, size)
        image = self._fonts[size].render(text, True, color)
        self._draw_image(image, center_x, center_y)

    def draw_panel(self, center_x: int, center_y: int) -> None:
        """Draw a black rectangle, to read a text over the game."""
        self._draw_image(self._panel, center_x, center_y)

    def draw_banner(self, text: str, center_x: int, center_y: int) -> None:
        """Draw a short message in a black strip."""
        self._draw_image(self._banner, center_x, center_y)
        self.draw_text(text, center_x, center_y, 70, YELLOW)

    def _draw_image(
        self, image: pygame.Surface, center_x: int, center_y: int
    ) -> None:
        """Copy an image to the window, around a central point."""
        left = center_x - image.get_width() // 2
        top = center_y - image.get_height() // 2
        self._window.blit(image, (left, top))

    def draw_picture(self, name: str, center_x: int, center_y: int) -> None:
        """Draw one of the pictures of sprites.py around a central point."""
        self._draw_image(self._pictures[name], center_x, center_y)

    def draw_dot(self, center_x: int, center_y: int) -> None:
        """Draw a small dot around a central point."""
        self._draw_image(self._dot, center_x, center_y)

    def draw_flat_wall(self, x: int, y: int) -> None:
        """Draw a horizontal wall that starts at a corner of a cell."""
        half = self._wall_size // 2
        self._window.blit(self._wall_flat, (x - half, y - half))

    def draw_tall_wall(self, x: int, y: int) -> None:
        """Draw a vertical wall that starts at a corner of a cell."""
        half = self._wall_size // 2
        self._window.blit(self._wall_tall, (x - half, y - half))

    def present(self) -> None:
        """Show on the screen everything drawn since the last time."""
        pygame.display.flip()

    def tick(self, fps: int) -> float:
        """Wait to respect the limit. Return the frame time in ms."""
        return self._clock.tick(fps)

    def close(self) -> None:
        """Close the window."""
        pygame.quit()
