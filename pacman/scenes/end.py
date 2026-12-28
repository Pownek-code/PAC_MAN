from pacman.gfx import WHITE, WINDOW_SIZE, YELLOW, Key, Press
from pacman.highscores import MAX_NAME_LENGTH, is_allowed
from pacman.scenes.base import Context, Scene

MIDDLE = WINDOW_SIZE // 2


class EndScene(Scene):
    """The end of a game, won or lost, where the player types a name."""

    def __init__(
        self, context: Context, title: str, message: str, score: int
    ) -> None:
        """Prepare the texts and an empty name."""
        super().__init__(context)
        self._title = title
        self._message = message
        self._score = score
        self._name = ""

    def handle_key(self, key: Press) -> None:
        """Type the name, save it with Enter, or skip with Escape."""
        if key == Key.ESCAPE:
            self._stack.back_to_first()
        elif key == Key.ENTER:
            self._save()
        elif key == Key.BACKSPACE:
            self._name = self._name[:-1]
        elif isinstance(key, str) and is_allowed(key):
            self._name = (self._name + key)[:MAX_NAME_LENGTH]

    def draw(self) -> None:
        """Draw the result and the name being typed."""
        self._gfx.draw_text(self._title, MIDDLE, 180, 90, YELLOW)
        self._gfx.draw_text(self._message, MIDDLE, 260, 36, WHITE)
        self._gfx.draw_text(f"Score {self._score}", MIDDLE, 340, 56, WHITE)
        self._gfx.draw_text("Type your name:", MIDDLE, 440, 36, WHITE)
        self._gfx.draw_text(self._name + "_", MIDDLE, 500, 56, YELLOW)
        self._gfx.draw_text(
            "Enter: save     Escape: skip", MIDDLE, 720, 28, YELLOW
        )

    def _save(self) -> None:
        """Save the score if there is a name, then open the main menu."""
        name = self._name.strip()
        if name:
            self._context.highscores.add(name, self._score)
            self._stack.back_to_first()
