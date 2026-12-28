from enum import IntEnum

Maze = list[list[int]]
Cell = tuple[int, int]

CLOSED = 15  # a cell with its four walls closed


class Side(IntEnum):
    """The four sides of a cell. Each value is the bit of its wall."""

    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8


def has_wall(maze: Maze, x: int, y: int, side: Side) -> bool:
    """Return True if the cell has a wall on this side."""
    return (maze[y][x] & side) != 0


def corners(maze: Maze) -> list[Cell]:
    """Return the four corner cells of the maze."""
    right = len(maze[0]) - 1
    bottom = len(maze) - 1
    return [(0, 0), (right, 0), (0, bottom), (right, bottom)]


def open_cells(maze: Maze) -> set[Cell]:
    """Return every cell a character can walk in."""
    cells = set()
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            if maze[y][x] != CLOSED:
                cells.add((x, y))
    return cells


def start_cell(maze: Maze) -> Cell:
    """Return the open cell closest to the middle of the maze.

    The middle itself can be closed, because of the "42" drawn there.
    """
    middle_x = len(maze[0]) // 2
    middle_y = len(maze) // 2

    def distance(cell: Cell) -> int:
        """Return the number of cells to the middle, ignoring walls."""
        return abs(cell[0] - middle_x) + abs(cell[1] - middle_y)

    return min(sorted(open_cells(maze)), key=distance)
