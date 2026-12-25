from pacman.engine.mover import MOVES, OPPOSITE, Mover
from pacman.engine.paths import distances_to
from pacman.engine.player import Player
from pacman.engine.targets import Target
from pacman.maze import Cell, Maze, Side

SPEED = 3.2  # cells per second, a bit slower than the player


class Ghost(Mover):
    """A ghost that takes the shortest way to its target."""

    def __init__(
        self, maze: Maze, home: Cell, player: Player, target: Target
    ) -> None:
        super().__init__(maze, *home, SPEED)
        self._home = home
        self._player = player
        self._target = target

    def go_home(self) -> None:
        """Go back to its corner at once."""
        self.place(*self._home)

    def _choose_direction(self) -> None:
        cell = (self._x, self._y)
        target = self._target(self._player, cell, self._home)
        distances = distances_to(self._maze, target)

        def distance_after(side: Side) -> int:
            dx, dy = MOVES[side]
            return distances[(self._x + dx, self._y + dy)]

        self._direction = min(
            self._exits(), key=distance_after, default=None
        )

    def _exits(self) -> list[Side]:
        """Return the open sides, without the way back if possible."""
        exits = [side for side in Side if self._is_open(side)]
        if self._direction is not None and len(exits) > 1:
            exits.remove(OPPOSITE[self._direction])
        return exits
