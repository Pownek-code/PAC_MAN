from enum import IntEnum

Maze = list[list[int]]
Cell = tuple[int, int]


class Side(IntEnum):
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8


SMALL_MAZE: Maze = [
    [9, 3, 9, 5, 1, 5, 5, 5, 3],
    [8, 6, 10, 9, 2, 9, 1, 3, 10],
    [12, 3, 10, 8, 2, 10, 12, 2, 10],
    [9, 2, 8, 4, 2, 8, 5, 4, 2],
    [8, 2, 8, 5, 4, 4, 3, 9, 2],
    [10, 8, 4, 1, 5, 1, 4, 0, 2],
    [10, 12, 5, 4, 5, 4, 5, 2, 10],
    [8, 3, 9, 1, 1, 1, 5, 2, 10],
    [12, 4, 6, 12, 4, 4, 5, 4, 6],
]


def has_wall(maze: Maze, x: int, y: int, side: Side) -> bool:
    return (maze[y][x] & side) != 0


def corners(maze: Maze) -> list[Cell]:
    """Return the four corner cells of the maze."""
    right = len(maze[0]) - 1
    bottom = len(maze) - 1
    return [(0, 0), (right, 0), (0, bottom), (right, bottom)]
