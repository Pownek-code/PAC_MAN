from pacman.config import Config
from pacman.gfx import BLACK, Gfx
from pacman.highscores import Highscores
from pacman.scenes.base import Context
from pacman.scenes.menu import MenuScene

STEP = 1 / 60
MAX_FRAME_TIME = 0.25


class App:
    """The game loop. It runs the screen on top of the stack."""

    def __init__(self, gfx: Gfx, config: Config) -> None:
        """Create what the screens share, and open the main menu."""
        self._gfx = gfx
        context = Context(gfx, config, Highscores(config.highscore_filename))
        self._stack = context.stack
        self._stack.push(MenuScene(context))

    def run(self) -> None:
        """Run until the player leaves, then always close the window."""
        try:
            self._loop()
        finally:
            self._gfx.close()

    def _loop(self) -> None:
        """Read the keys, update the top screen and draw it, on repeat."""
        dt = 0.0
        saved_time = 0.0
        while not self._stack.is_empty():
            wants_quit, pressed = self._gfx.read_input()
            if wants_quit:
                return
            for key in pressed:
                if not self._stack.is_empty():
                    self._stack.top().handle_key(key)

            saved_time += min(dt, MAX_FRAME_TIME)
            while saved_time >= STEP:
                if not self._stack.is_empty():
                    self._stack.top().update(STEP)
                saved_time -= STEP

            if not self._stack.is_empty():
                self._gfx.clear(BLACK)
                self._stack.top().draw()
                self._gfx.present()
            dt = self._gfx.tick(120) / 1000
