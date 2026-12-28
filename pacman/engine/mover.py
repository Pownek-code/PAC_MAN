from pacman.maze import Cell, Maze, Side, has_wall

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


class Mover:
    """Something that slides from cell to cell.

    It only knows how to move. Each kind of mover decides where to go by
    writing its own _choose_direction.
    """

    def __init__(self, maze: Maze, x: int, y: int, speed: float) -> None:
        """Stand still in a cell. The speed is in cells per second."""
        self._maze = maze
        self._x = x
        self._y = y
        self._speed = speed  # cells per second
        self._direction: Side | None = None
        self._progress = 0.0
        self.facing = Side.EAST  # the last direction, to draw it

    def position(self) -> tuple[float, float]:
        """Return the exact position, in cells."""
        if self._direction is None:
            return self._x, self._y
        dx, dy = MOVES[self._direction]
        return self._x + dx * self._progress, self._y + dy * self._progress

    def nearest_cell(self) -> Cell:
        """Return the cell whose centre is the closest."""
        x, y = self.position()
        return round(x), round(y)

    def place(self, x: int, y: int) -> None:
        """Put it in a cell, standing still."""
        self._x = x
        self._y = y
        self._direction = None
        self._progress = 0.0

    def update(self, step: float) -> None:
        """Move forward by one step of time."""
        if self._direction is None:
            self._choose_direction()
        if self._direction is None:
            return

        self.facing = self._direction
        self._progress += self._speed * step
        if self._progress >= 1:
            self._enter_next_cell()

    def is_moving(self) -> bool:
        """Return False when it is stopped, for example by a wall."""
        return self._direction is not None

    def _choose_direction(self) -> None:
        """Decide where to go from the current cell."""
        raise NotImplementedError

    def _enter_next_cell(self) -> None:
        """Arrive in the next cell and choose where to go from there."""
        self._advance()
        self._progress -= 1
        self._choose_direction()
        if self._direction is None:
            self._progress = 0.0

    def _turn_back(self) -> None:
        """Go the other way, even between two cells."""
        if self._direction is not None:
            self._advance()
            self._direction = OPPOSITE[self._direction]
            self._progress = 1 - self._progress

    def _advance(self) -> None:
        """Belong to the next cell in the current direction."""
        if self._direction is not None:
            dx, dy = MOVES[self._direction]
            self._x += dx
            self._y += dy

    def _is_open(self, side: Side) -> bool:
        """Return True if there is no wall on this side of the cell."""
        return not has_wall(self._maze, self._x, self._y, side)
