from pacman.maze import Cell, Maze, corners, open_cells

REACH = 0.2  # how close the player must be to eat, in cells
PACGUM_POINTS = 10
SUPER_PACGUM_POINTS = 50
GHOST_POINTS = 200


class Rules:
    """What can be eaten in the level, and the score."""

    def __init__(self, maze: Maze, start: Cell) -> None:
        cells = open_cells(maze) - {start}
        self.super_pacgums = cells & set(corners(maze))
        self.pacgums = cells - self.super_pacgums
        self.score = 0

    def update(self, x: float, y: float) -> bool:
        """Eat what is at the player's exact position, if anything.

        Return True if it was a super-pacgum.
        """
        cell = (round(x), round(y))
        if abs(x - cell[0]) > REACH or abs(y - cell[1]) > REACH:
            return False
        if cell in self.pacgums:
            self.pacgums.remove(cell)
            self.score += PACGUM_POINTS
        elif cell in self.super_pacgums:
            self.super_pacgums.remove(cell)
            self.score += SUPER_PACGUM_POINTS
            return True
        return False

    def eat_ghost(self) -> None:
        """Add the points for a ghost."""
        self.score += GHOST_POINTS

    def is_won(self) -> bool:
        """Return True once there is nothing left to eat."""
        return not self.pacgums and not self.super_pacgums
