from pacman.engine.ghost import Ghost
from pacman.engine.player import Player
from pacman.engine.rules import Rules
from pacman.maze import Cell, Maze, Side, corners


class Engine:
    """The game world. It knows nothing about windows or keys."""

    def __init__(self, maze: Maze, start: Cell) -> None:
        self.maze = maze
        self.player = Player(maze, *start)
        self.ghosts = [Ghost(maze, corners(maze)[0], self.player)]
        self.rules = Rules(maze, start)

    def turn(self, side: Side) -> None:
        """Tell the player where to go."""
        self.player.turn(side)

    def update(self, step: float) -> None:
        """Move the whole world forward by one step of time."""
        if self.rules.is_won():
            return
        self.player.update(step)
        for ghost in self.ghosts:
            ghost.update(step)
        self.rules.update(*self.player.position())
