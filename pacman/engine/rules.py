from pacman.maze import Maze

Cell = tuple[int, int]

CLOSED = 15  # a cell with its four walls closed


class Rules:
    """What can be eaten in the level."""

    def __init__(self, maze: Maze, start: Cell) -> None:
        self.pacgums = self._open_cells(maze) - {start}

    def _open_cells(self, maze: Maze) -> set[Cell]:
        """Return every cell the player can walk in."""
        cells = set()
        for y in range(len(maze)):
            for x in range(len(maze[y])):
                if maze[y][x] != CLOSED:
                    cells.add((x, y))
        return cells
