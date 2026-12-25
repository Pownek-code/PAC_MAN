from collections import deque

from pacman.engine.mover import MOVES
from pacman.maze import Cell, Maze, Side, has_wall


def distances_to(maze: Maze, goal: Cell) -> dict[Cell, int]:
    """Return how many moves each cell is away from the goal.

    It spreads out from the goal like water: first the cells at distance 1,
    then those at distance 2, and so on (breadth-first search).
    """
    distances = {goal: 0}
    to_visit = deque([goal])
    while to_visit:
        x, y = to_visit.popleft()
        for side in Side:
            if has_wall(maze, x, y, side):
                continue
            dx, dy = MOVES[side]
            neighbour = (x + dx, y + dy)
            if neighbour not in distances:
                distances[neighbour] = distances[(x, y)] + 1
                to_visit.append(neighbour)
    return distances
