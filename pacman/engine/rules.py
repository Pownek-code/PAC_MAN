from pacman.maze import Maze

Cell = tuple[int, int]

CLOSED = 15  # a cell with its four walls closed
REACH = 0.2  # how close the player must be to eat, in cells
PACGUM_POINTS = 10


class Rules:
    """What can be eaten in the level, and the score."""

    def __init__(self, maze: Maze, start: Cell) -> None:
        self.pacgums = self._open_cells(maze) - {start}
        self.score = 0

    def update(self, x: float, y: float) -> None:
        """Eat what is at the player's exact position, if anything."""
        cell = (round(x), round(y))
        if abs(x - cell[0]) > REACH or abs(y - cell[1]) > REACH:
            return
        if cell in self.pacgums:
            self.pacgums.remove(cell)
            self.score += PACGUM_POINTS

    def _open_cells(self, maze: Maze) -> set[Cell]:
        """Return every cell the player can walk in."""
        cells = set()
        for y in range(len(maze)):
            for x in range(len(maze[y])):
                if maze[y][x] != CLOSED:
                    cells.add((x, y))
        return cells
