from enum import Enum

from pacman.engine.mover import MOVES, OPPOSITE, Mover
from pacman.engine.paths import distances_to
from pacman.engine.player import Player
from pacman.engine.targets import Target
from pacman.maze import Cell, Maze, Side

SPEED = 2.4  # cells per second, slower than the player
EDIBLE_SPEED = 1.6
EDIBLE_TIME = 6.0  # seconds
EATEN_TIME = 5.0
WARNING_TIME = 2.0  # it blinks before it chases again


class Mode(Enum):
    CHASE = "chase"
    EDIBLE = "edible"
    EATEN = "eaten"


class Ghost(Mover):
    """A ghost that chases, runs away when edible, and comes back when eaten.

    When it chases, it takes the shortest way to its target.
    """

    def __init__(
        self, maze: Maze, home: Cell, player: Player, target: Target
    ) -> None:
        super().__init__(maze, *home, SPEED)
        self.home = home
        self._player = player
        self._target = target
        self.mode = Mode.CHASE
        self._time_left = 0.0  # before it chases again

    def go_home(self) -> None:
        """Go back to its corner at once, ready to chase."""
        self.place(*self.home)
        self.mode = Mode.CHASE
        self._speed = SPEED

    def become_edible(self) -> None:
        """Turn around and run away for a while."""
        if self.mode == Mode.EATEN:
            return
        if self.mode == Mode.CHASE:
            self._turn_back()
        self.mode = Mode.EDIBLE
        self._speed = EDIBLE_SPEED
        self._time_left = EDIBLE_TIME

    def be_eaten(self) -> None:
        """Disappear for a while, then come back to its corner."""
        self.mode = Mode.EATEN
        self._time_left = EATEN_TIME

    def is_recovering(self) -> bool:
        """Return True just before an edible ghost chases again."""
        return self.mode == Mode.EDIBLE and self._time_left < WARNING_TIME

    def update(self, step: float) -> None:
        """Move the ghost and change its mode when the time is up."""
        if self.mode != Mode.CHASE:
            self._time_left -= step
            if self._time_left <= 0:
                self._chase_again()
        if self.mode != Mode.EATEN:
            super().update(step)

    def _chase_again(self) -> None:
        if self.mode == Mode.EATEN:
            self.go_home()
        self.mode = Mode.CHASE
        self._speed = SPEED

    def _choose_direction(self) -> None:
        if self.mode == Mode.EDIBLE:
            target = self._player.nearest_cell()
        else:
            cell = (self._x, self._y)
            target = self._target(self._player, cell, self.home)
        distances = distances_to(self._maze, target)

        def distance_after(side: Side) -> int:
            dx, dy = MOVES[side]
            return distances[(self._x + dx, self._y + dy)]

        # Running away is chasing the other way: take the longest distance.
        pick = max if self.mode == Mode.EDIBLE else min
        self._direction = pick(
            self._exits(), key=distance_after, default=None
        )

    def _exits(self) -> list[Side]:
        """Return the open sides, without the way back if possible."""
        exits = [side for side in Side if self._is_open(side)]
        if self._direction is not None and len(exits) > 1:
            exits.remove(OPPOSITE[self._direction])
        return exits
