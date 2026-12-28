from collections.abc import Callable

from pacman.gfx import WHITE, WINDOW_SIZE, YELLOW, Gfx, Key, Press


class Options:
    """A list of choices, each with the function to call."""

    def __init__(self, choices: list[tuple[str, Callable[[], None]]]) -> None:
        """Select the first choice."""
        self._choices = choices
        self._selected = 0

    def handle_key(self, key: Press) -> None:
        """Move the selection with the arrows, choose with Enter."""
        if key == Key.UP:
            self._selected = (self._selected - 1) % len(self._choices)
        elif key == Key.DOWN:
            self._selected = (self._selected + 1) % len(self._choices)
        elif key == Key.ENTER:
            _, action = self._choices[self._selected]
            action()

    def draw(self, gfx: Gfx, top: int) -> None:
        """Draw the choices, with the selected one in yellow."""
        for i, (label, _) in enumerate(self._choices):
            color = WHITE
            if i == self._selected:
                color = YELLOW
                label = f"> {label} <"
            gfx.draw_text(label, WINDOW_SIZE // 2, top + i * 60, 40, color)
