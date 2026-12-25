"""The only file that knows the A-Maze-ing package."""

from pacman.maze import Maze, Side, has_wall


class MazeError(Exception):
    """The package could not give us a maze we can use."""


def generate_maze(width: int, height: int, seed: int = 0) -> Maze:
    """Ask the package for a maze. The same seed gives the same maze.

    A seed of 0 gives a random maze. Raise MazeError if anything goes wrong.
    """
    try:
        # Imported here so that a missing package is also a MazeError.
        from mazegenerator import MazeGenerator

        generator = MazeGenerator(
            size=(width, height), perfect=False, seed=seed
        )
        maze = [[int(cell) for cell in row] for row in generator.maze]
    except Exception as error:  # we can't know what the package may raise
        raise MazeError(f"cannot generate the maze: {error}") from error
    _check(maze, width, height)
    return maze


def _check(maze: Maze, width: int, height: int) -> None:
    """Refuse a maze with the wrong size or with holes in its walls."""
    if width < 1 or height < 1 or len(maze) != height:
        raise MazeError("the maze has the wrong size")
    if any(len(row) != width for row in maze):
        raise MazeError("the maze has the wrong size")

    for y in range(height):
        for x in range(width):
            east = has_wall(maze, x, y, Side.EAST)
            south = has_wall(maze, x, y, Side.SOUTH)
            if x == 0 and not has_wall(maze, x, y, Side.WEST):
                raise MazeError("the maze is open on the left")
            if y == 0 and not has_wall(maze, x, y, Side.NORTH):
                raise MazeError("the maze is open at the top")
            if x == width - 1:
                if not east:
                    raise MazeError("the maze is open on the right")
            elif east != has_wall(maze, x + 1, y, Side.WEST):
                raise MazeError(f"cells ({x}, {y}) and its right disagree")
            if y == height - 1:
                if not south:
                    raise MazeError("the maze is open at the bottom")
            elif south != has_wall(maze, x, y + 1, Side.NORTH):
                raise MazeError(f"cells ({x}, {y}) and below disagree")
