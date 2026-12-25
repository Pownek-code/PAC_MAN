import pygame

from pacman.maze import Side

Color = tuple[int, int, int]

WINDOW_SIZE = 800

YELLOW: Color = (255, 255, 0)
BLUE: Color = (33, 33, 255)
PEACH: Color = (255, 184, 151)
RED: Color = (255, 0, 0)
PINK: Color = (255, 184, 255)
CYAN: Color = (0, 255, 255)
ORANGE: Color = (255, 184, 82)
PALE_BLUE: Color = (120, 160, 255)

ARROWS = {
    pygame.K_UP: Side.NORTH,
    pygame.K_RIGHT: Side.EAST,
    pygame.K_DOWN: Side.SOUTH,
    pygame.K_LEFT: Side.WEST,
}


class Gfx:
    def __init__(self) -> None:
        pygame.init()
        self._window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
        self._clock = pygame.time.Clock()
        self.set_cell_size(72)

    def set_cell_size(self, cell_size: int) -> None:
        """Make every image again, in proportion to the cells."""
        self._wall_size = max(2, cell_size // 12)
        self._square_size = cell_size // 2
        self._dot_size = max(2, cell_size // 9)
        self._big_dot_size = cell_size // 4

        self._squares = {
            color: self._make_image(
                self._square_size, self._square_size, color
            )
            for color in (YELLOW, RED, PINK, CYAN, ORANGE, PALE_BLUE)
        }
        self._dot = self._make_image(self._dot_size, self._dot_size, PEACH)
        self._big_dot = self._make_image(
            self._big_dot_size, self._big_dot_size, PEACH
        )

        wall_length = cell_size + self._wall_size
        self._wall_flat = self._make_image(wall_length, self._wall_size, BLUE)
        self._wall_tall = self._make_image(self._wall_size, wall_length, BLUE)

    def _make_image(
        self, width: int, height: int, color: Color
    ) -> pygame.Surface:
        image = pygame.Surface((width, height))
        for y in range(height):
            for x in range(width):
                image.set_at((x, y), color)
        return image

    def read_input(self) -> tuple[bool, list[Side]]:
        wants_quit = False
        pressed = []
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                wants_quit = True
            elif event.type == pygame.KEYDOWN and event.key in ARROWS:
                pressed.append(ARROWS[event.key])
        return wants_quit, pressed

    def clear(self, color: Color) -> None:
        self._window.fill(color)

    def draw_square(self, color: Color, center_x: int, center_y: int) -> None:
        half = self._square_size // 2
        self._window.blit(
            self._squares[color], (center_x - half, center_y - half)
        )

    def draw_dot(self, center_x: int, center_y: int) -> None:
        half = self._dot_size // 2
        self._window.blit(self._dot, (center_x - half, center_y - half))

    def draw_big_dot(self, center_x: int, center_y: int) -> None:
        half = self._big_dot_size // 2
        self._window.blit(self._big_dot, (center_x - half, center_y - half))

    def draw_flat_wall(self, x: int, y: int) -> None:
        half = self._wall_size // 2
        self._window.blit(self._wall_flat, (x - half, y - half))

    def draw_tall_wall(self, x: int, y: int) -> None:
        half = self._wall_size // 2
        self._window.blit(self._wall_tall, (x - half, y - half))

    def present(self) -> None:
        pygame.display.flip()

    def tick(self, fps: int) -> float:
        return self._clock.tick(fps)

    def close(self) -> None:
        pygame.quit()
