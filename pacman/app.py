from pacman.gfx import Gfx

STEP = 1 / 60
MAX_FRAME_TIME = 0.25


class App:
    def __init__(self, gfx: Gfx) -> None:
        self._gfx = gfx
        self._x = 20.0
        self._y = 20

    def run(self) -> None:
        running = True
        speed = 300
        dt = 0.0
        saved_time = 0.0
        while running:
            if self._gfx.quit_requested():
                running = False

            saved_time += min(dt, MAX_FRAME_TIME)
            while saved_time >= STEP:
                self._x += speed * STEP
                saved_time -= STEP

            self._gfx.clear((0, 0, 0))
            self._gfx.draw_square(round(self._x), self._y)
            self._gfx.present()
            dt = self._gfx.tick(120) / 1000

        self._gfx.close()
