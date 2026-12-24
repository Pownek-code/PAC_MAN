from pacman.gfx import Gfx


class App:
    def __init__(self, gfx: Gfx) -> None:
        self._gfx = gfx
        self._x = 20
        self._y = 20

    def run(self) -> None:
        running = True
        pixels = 5
        while running:
            if self._gfx.quit_requested():
                running = False

            self._gfx.clear((0, 0, 0))
            self._x += pixels
            self._gfx.draw_square(self._x , self._y)
            self._gfx.present()
            self._gfx.tick(60)

        self._gfx.close()
