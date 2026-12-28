from pacman.gfx import WINDOW_SIZE, YELLOW, Key, Press
from pacman.scenes.base import Context, Scene
from pacman.scenes.options import Options

MIDDLE = WINDOW_SIZE // 2


class PauseScene(Scene):
    """A panel over the game, which waits below in the stack."""

    def __init__(self, context: Context, game: Scene) -> None:
        """Keep the game, to draw it behind the panel."""
        super().__init__(context)
        self._game = game
        self._options = Options([
            ("Resume", self._stack.pop),
            ("Main menu", self._stack.back_to_first),
        ])

    def handle_key(self, key: Press) -> None:
        """Resume with Escape or P, or let the options react."""
        if key in (Key.ESCAPE, "p", "P"):
            self._stack.pop()
        else:
            self._options.handle_key(key)

    def draw(self) -> None:
        """Draw the frozen game, then the panel on top."""
        self._game.draw()
        self._gfx.draw_panel(MIDDLE, MIDDLE)
        self._gfx.draw_text("Pause", MIDDLE, MIDDLE - 80, 64, YELLOW)
        self._options.draw(self._gfx, MIDDLE + 10)
