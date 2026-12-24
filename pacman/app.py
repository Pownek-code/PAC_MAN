from pacman.gfx import Gfx


class App:
    def __init__(self, gfx: Gfx) -> None:
        self._gfx = gfx
        self._x = 20.0
        self._y = 20

    def run(self) -> None:
        running = True
        speed = 5
        dt = 0.0
        while running:
            if self._gfx.quit_requested():
                running = False

            self._x += speed * dt
            self._gfx.clear((0, 0, 0))
            self._gfx.draw_square(round(self._x), self._y)
            self._gfx.present()
            dt = self._gfx.tick(120) / 1000

        self._gfx.close()
