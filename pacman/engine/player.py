from pacman.engine.mover import MOVES, OPPOSITE, Mover
from pacman.maze import Cell, Maze, Side, has_wall

SPEED = 5.0  # cells per second


class Player(Mover):
    """The character moved by the arrow keys."""

    def __init__(self, maze: Maze, x: int, y: int) -> None:
        """Stand still in a cell, before any key is pressed."""
        super().__init__(maze, x, y, SPEED)
        self._wanted: Side | None = None

    def turn(self, side: Side) -> None:
        """Remember the direction the player wants to take."""
        self._wanted = side

    def cell_ahead(self, distance: int) -> Cell:
        """Return the cell in front of the player, stopping at walls."""
        x, y = self.nearest_cell()
        if self._direction is None:
            return x, y
        dx, dy = MOVES[self._direction]
        for _ in range(distance):
            if has_wall(self._maze, x, y, self._direction):
                break
            x += dx
            y += dy
        return x, y

    def place(self, x: int, y: int) -> None:
        """Put the player in a cell and forget the last key."""
        super().place(x, y)
        self._wanted = None

    def update(self, step: float) -> None:
        """Move the player forward by one step of time."""
        if self._direction is not None:
            if self._wanted == OPPOSITE[self._direction]:
                self._turn_back()
        super().update(step)

    def _choose_direction(self) -> None:
        """Go where the player wants, else straight on, else stop."""
        if self._wanted is not None and self._is_open(self._wanted):
            self._direction = self._wanted
        elif self._direction is not None and not self._is_open(
            self._direction
        ):
            self._direction = None
