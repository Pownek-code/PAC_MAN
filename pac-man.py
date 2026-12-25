import sys

from pacman.app import App
from pacman.generator import MazeError, generate_maze
from pacman.gfx import Gfx

WIDTH = 15
HEIGHT = 15
SEED = 42


def main() -> int:
    """Start the game. Return 0 if all went well, 1 otherwise."""
    try:
        maze = generate_maze(WIDTH, HEIGHT, SEED)
    except MazeError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    App(Gfx(), maze).run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
