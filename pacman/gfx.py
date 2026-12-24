import pygame


class Gfx:
    def __init__(self) -> None:
        pygame.init()
        self._window = pygame.display.set_mode((800, 800))
        self._clock = pygame.time.Clock()
        self._square = self._make_square(40, (255, 255, 0))

    def _make_square(
        self, size: int, color: tuple[int, int, int]
    ) -> pygame.Surface:
        square = pygame.Surface((size, size))
        for y in range(size):
            for x in range(size):
                square.set_at((x, y), color)
        return square

    def quit_requested(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
        return False

    def clear(self, color: tuple[int, int, int]) -> None:
        self._window.fill(color)

    def draw_square(self, x: int, y: int) -> None:
        self._window.blit(self._square, (x, y))

    def present(self) -> None:
        pygame.display.flip()

    def tick(self, fps: int) -> float:
        return self._clock.tick(fps)

    def close(self) -> None:
        pygame.quit()
