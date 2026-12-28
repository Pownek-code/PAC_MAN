from enum import Enum

from pacman.config import Config
from pacman.engine.cheats import Cheats
from pacman.engine.ghost import Ghost, Mode
from pacman.engine.player import Player
from pacman.engine.rules import Rules
from pacman.engine.targets import ambush, chase, shy, surprise
from pacman.maze import Maze, Side, corners, start_cell

TOUCH = 0.5  # how close a ghost must be to touch the player, in cells
CHEAT_SPEED = 2  # how many times faster the player goes


class Status(Enum):
    """How the level is going."""

    PLAYING = "playing"
    WON = "won"
    LOST = "lost"


class Engine:
    """The game world. It knows nothing about windows or keys."""

    def __init__(
        self, maze: Maze, config: Config, lives: int, score: int,
        cheats: Cheats, ghost_speed: float,
    ) -> None:
        """Build the world of one level, with everyone in place."""
        self.maze = maze
        self.lives = lives
        self.cheats = cheats
        self._max_time = float(config.level_max_time)
        self.time_left = self._max_time
        self.status = Status.PLAYING
        self._start = start_cell(maze)
        self.player = Player(maze, *self._start)
        self.ghosts = [
            Ghost(maze, home, self.player, target, ghost_speed)
            for home, target in zip(
                corners(maze), [chase, ambush, surprise, shy]
            )
        ]
        self.rules = Rules(maze, self._start, config, score)

    def turn(self, side: Side) -> None:
        """Tell the player where to go."""
        self.player.turn(side)

    def update(self, step: float) -> None:
        """Move the whole world forward by one step of time."""
        if self.status != Status.PLAYING:
            return
        self._update_clock(step)
        if self.status != Status.PLAYING:
            return
        if self.cheats.fast_player:
            self.player.update(step * CHEAT_SPEED)
        else:
            self.player.update(step)
        if not self.cheats.frozen_ghosts:
            for ghost in self.ghosts:
                ghost.update(step)
        if self.rules.update(*self.player.position()):
            for ghost in self.ghosts:
                ghost.become_edible()
        if self.rules.is_won():
            self.status = Status.WON
            return
        for ghost in self.ghosts:
            if not self._touches_player(ghost):
                continue
            if ghost.mode == Mode.EDIBLE:
                ghost.be_eaten()
                self.rules.eat_ghost()
            elif ghost.mode == Mode.CHASE and not self.cheats.invincible:
                self._lose_life()
                return

    def skip_level(self) -> None:
        """Win the level at once."""
        self.status = Status.WON

    def _update_clock(self, step: float) -> None:
        """When the time is up, take a life and start the clock again."""
        if self.cheats.stopped_clock:
            return
        self.time_left -= step
        if self.time_left <= 0:
            self.time_left = self._max_time
            if not self.cheats.invincible:
                self._lose_life()

    def _touches_player(self, ghost: Ghost) -> bool:
        """Return True if the ghost is close enough to the player."""
        x, y = self.player.position()
        ghost_x, ghost_y = ghost.position()
        return abs(x - ghost_x) + abs(y - ghost_y) < TOUCH

    def _lose_life(self) -> None:
        """Take a life, then put everyone back or end the game."""
        self.lives -= 1
        if self.lives == 0:
            self.status = Status.LOST
            return
        self.player.place(*self._start)
        for ghost in self.ghosts:
            ghost.go_home()
