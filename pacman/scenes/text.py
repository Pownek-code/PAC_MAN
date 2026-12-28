from pacman.gfx import WHITE, WINDOW_SIZE, YELLOW, Key, Press
from pacman.scenes.base import Context, Scene

MIDDLE = WINDOW_SIZE // 2


class TextScene(Scene):
    """A screen with a title and some lines, such as the instructions."""

    def __init__(
        self, context: Context, title: str, lines: list[str]
    ) -> None:
        """Keep the title and the lines to draw."""
        super().__init__(context)
        self._title = title
        self._lines = lines

    def handle_key(self, key: Press) -> None:
        """Go back with Enter or Escape."""
        if key in (Key.ENTER, Key.ESCAPE):
            self._stack.pop()

    def draw(self) -> None:
        """Draw the title and the lines."""
        self._gfx.draw_text(self._title, MIDDLE, 120, 64, YELLOW)
        for i, line in enumerate(self._lines):
            self._gfx.draw_text(line, MIDDLE, 230 + i * 40, 32, WHITE)
        self._gfx.draw_text("Enter: back", MIDDLE, 720, 28, YELLOW)
