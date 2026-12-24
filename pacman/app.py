from pacman.gfx import Gfx


class App:
    def __init__(self, gfx: Gfx) -> None:
        self._gfx = gfx

    def run(self) -> None:
        running = True
        while running:
            if self._gfx.quit_requested():
                running = False

            self._gfx.clear((0, 0, 0))
            self._gfx.present()
            self._gfx.tick(60)

        self._gfx.close()
