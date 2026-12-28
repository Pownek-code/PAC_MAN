from __future__ import annotations

from dataclasses import dataclass, field

from pacman.config import Config
from pacman.gfx import Gfx, Press
from pacman.highscores import Highscores


class SceneStack:
    """A pile of screens. Only the one on top is active."""

    def __init__(self) -> None:
        """Start with an empty pile."""
        self._scenes: list[Scene] = []

    def is_empty(self) -> bool:
        """Return True when there is no screen left: the game is over."""
        return not self._scenes

    def top(self) -> Scene:
        """Return the active screen."""
        return self._scenes[-1]

    def push(self, scene: Scene) -> None:
        """Put a screen on top. The one below waits."""
        self._scenes.append(scene)

    def pop(self) -> None:
        """Remove the top screen and go back to the one below."""
        self._scenes.pop()

    def replace(self, scene: Scene) -> None:
        """Swap the top screen for another one."""
        self._scenes[-1] = scene

    def back_to_first(self) -> None:
        """Remove every screen except the first one, the main menu."""
        del self._scenes[1:]

    def clear(self) -> None:
        """Remove every screen, which ends the program."""
        self._scenes.clear()


@dataclass
class Context:
    """What all the screens share."""

    gfx: Gfx
    config: Config
    highscores: Highscores
    stack: SceneStack = field(default_factory=SceneStack)


class Scene:
    """One screen of the game, such as the menu or a level."""

    def __init__(self, context: Context) -> None:
        """Keep what the screens share."""
        self._context = context
        self._gfx = context.gfx
        self._stack = context.stack

    def handle_key(self, key: Press) -> None:
        """React to a key press."""

    def update(self, step: float) -> None:
        """Move forward by one step of time."""

    def draw(self) -> None:
        """Draw the screen."""
        raise NotImplementedError
