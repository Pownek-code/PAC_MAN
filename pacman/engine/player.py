from pacman.maze import Maze, Side, has_wall

SPEED = 2.0  # cells per second

MOVES = {
    Side.NORTH: (0, -1),
    Side.EAST: (1, 0),
    Side.SOUTH: (0, 1),
    Side.WEST: (-1, 0),
}

OPPOSITE = {
    Side.NORTH: Side.SOUTH,
    Side.EAST: Side.WEST,
    Side.SOUTH: Side.NORTH,
    Side.WEST: Side.EAST,
}


class Player:
    """The player: a cell, a direction, and how far it is to the next cell."""

    def __init__(self, maze: Maze, x: int, y: int) -> None:
        self._maze = maze
        self._x = x
        self._y = y
        self._direction: Side | None = None
        self._wanted: Side | None = None
        self._progress = 0.0

    def position(self) -> tuple[float, float]:
        """Return the exact position, in cells."""
        if self._direction is None:
            return self._x, self._y
        dx, dy = MOVES[self._direction]
        return self._x + dx * self._progress, self._y + dy * self._progress

    def turn(self, side: Side) -> None:
        """Remember the direction the player wants to take."""
        self._wanted = side

    def update(self, step: float) -> None:
        """Move the player forward by one step of time."""
        if self._direction is None:
            self._choose_direction()
        elif self._wanted == OPPOSITE[self._direction]:
            self._turn_back()

        if self._direction is None:
            return

        self._progress += SPEED * step
        if self._progress >= 1:
            self._enter_next_cell()

    def _enter_next_cell(self) -> None:
        self._advance()
        self._progress -= 1
        self._choose_direction()
        if self._direction is None:
            self._progress = 0.0

    def _choose_direction(self) -> None:
        if self._wanted is not None and self._is_open(self._wanted):
            self._direction = self._wanted
        elif self._direction is not None and not self._is_open(
            self._direction
        ):
            self._direction = None

    def _turn_back(self) -> None:
        self._advance()
        self._direction = self._wanted
        self._progress = 1 - self._progress

    def _advance(self) -> None:
        if self._direction is not None:
            dx, dy = MOVES[self._direction]
            self._x += dx
            self._y += dy

    def _is_open(self, side: Side) -> bool:
        return not has_wall(self._maze, self._x, self._y, side)
