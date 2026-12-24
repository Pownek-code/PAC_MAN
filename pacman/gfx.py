import pygame


class Gfx:
    def __init__(self) -> None:
        pygame.init()
        self._window = pygame.display.set_mode((800, 800))
        self._clock = pygame.time.Clock()

    def quit_requested(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
        return False

    def clear(self, color: tuple[int, int, int]) -> None:
        self._window.fill(color)

    def present(self) -> None:
        pygame.display.flip()

    def tick(self, fps: int) -> None:
        self._clock.tick(fps)

    def close(self) -> None:
        pygame.quit()
