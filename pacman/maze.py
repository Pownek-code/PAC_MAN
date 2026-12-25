from enum import IntEnum

Maze = list[list[int]]
Cell = tuple[int, int]


class Side(IntEnum):
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8


SMALL_MAZE: Maze = [
    [9, 1, 3],
    [10, 8, 2],
    [12, 4, 6],
]


def has_wall(maze: Maze, x: int, y: int, side: Side) -> bool:
    return (maze[y][x] & side) != 0
