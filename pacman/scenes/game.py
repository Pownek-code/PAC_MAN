from math import ceil

from pacman.engine.cheats import Cheats
from pacman.engine.engine import Engine, Status
from pacman.engine.ghost import Mode, speed_for
from pacman.generator import MazeError, generate_maze
from pacman.gfx import WHITE, WINDOW_SIZE, YELLOW, Key, Press
from pacman.maze import Side, has_wall
from pacman.scenes.base import Context, Scene
from pacman.scenes.end import EndScene
from pacman.scenes.pause import PauseScene

MARGIN = 60  # smallest empty space around the maze, in pixels
READY_TIME = 1.5  # seconds to get ready before the world moves

DIRECTIONS: dict[Press, Side] = {
    Key.UP: Side.NORTH,
    Key.RIGHT: Side.EAST,
    Key.DOWN: Side.SOUTH,
    Key.LEFT: Side.WEST,
    "w": Side.NORTH,
    "d": Side.EAST,
    "s": Side.SOUTH,
    "a": Side.WEST,
}


class GameScene(Scene):
    """A whole game: one engine per level, from the first to the last."""

    def __init__(self, context: Context) -> None:
        """Start a new game at the first level."""
        super().__init__(context)
        self._level = 1
        self._cheats = Cheats()
        self._cheat_mode = False
        self._time = 0.0  # for the animations
        self._engine = self._make_engine(context.config.lives, 0)
        self._start_level()

    def _make_engine(self, lives: int, score: int) -> Engine:
        """Build the world of the current level. May raise MazeError."""
        config = self._context.config
        size = config.level[self._level - 1]
        seed = config.seed if self._level == 1 else 0  # 0 means random
        maze = generate_maze(size.width, size.height, seed)
        speed = speed_for(self._level, len(config.level))
        return Engine(maze, config, lives, score, self._cheats, speed)

    def _start_level(self) -> None:
        """Announce the level and fit its maze in the window."""
        self._get_ready(f"Level {self._level}")
        self._fit_maze()

    def _get_ready(self, message: str) -> None:
        """Show a message, and wait a little before the world moves."""
        self._message = message
        self._ready_time = READY_TIME

    def _next_level(self) -> None:
        """Go to the next level, with the same lives and score."""
        if self._level == len(self._context.config.level):
            self._end("You win!", "Congratulations, you beat every level!")
            return
        self._level += 1
        try:
            self._engine = self._make_engine(
                self._engine.lives, self._engine.rules.score
            )
        except MazeError as error:
            print(f"Error: {error}")
            self._end("Game over", "The next maze could not be made.")
            return
        self._start_level()

    def _end(self, title: str, message: str) -> None:
        """Replace the game with the end screen."""
        score = self._engine.rules.score
        self._stack.replace(EndScene(self._context, title, message, score))

    def handle_key(self, key: Press) -> None:
        """Turn the player, pause, or cheat."""
        if isinstance(key, str):
            key = key.lower()
        if key in (Key.ESCAPE, "p"):
            self._stack.push(PauseScene(self._context, self))
        elif key in DIRECTIONS:
            self._engine.turn(DIRECTIONS[key])
        elif key == "c":
            self._switch_cheat_mode()
        elif self._cheat_mode:
            self._cheat(key)

    def _switch_cheat_mode(self) -> None:
        """Show or hide the cheats. Hiding them also turns them off."""
        self._cheat_mode = not self._cheat_mode
        self._cheats = Cheats()
        self._engine.cheats = self._cheats

    def _cheat(self, key: Press) -> None:
        """Switch the cheat of this key, or use it."""
        cheats = self._cheats
        if key == "i":
            cheats.invincible = not cheats.invincible
        elif key == "f":
            cheats.frozen_ghosts = not cheats.frozen_ghosts
        elif key == "g":
            cheats.fast_player = not cheats.fast_player
        elif key == "t":
            cheats.stopped_clock = not cheats.stopped_clock
        elif key == "l":
            self._engine.lives += 1
        elif key == "n":
            self._engine.skip_level()

    def update(self, step: float) -> None:
        """Move the world forward, then see if the level is over."""
        if self._ready_time > 0:
            self._ready_time -= step
            return
        self._time += step
        lives = self._engine.lives
        self._engine.update(step)
        if self._engine.status == Status.WON:
            self._next_level()
        elif self._engine.status == Status.LOST:
            self._end("Game over", "You have no lives left.")
        elif self._engine.lives < lives:
            self._get_ready("Ready!")

    def draw(self) -> None:
        """Draw the maze, the dots, the characters and the score."""
        self._draw_maze()
        self._draw_pacgums()
        self._draw_player()
        self._draw_ghosts()
        self._draw_hud()
        if self._cheat_mode:
            self._draw_cheats()
        if self._ready_time > 0:
            self._gfx.draw_banner(
                self._message, WINDOW_SIZE // 2, WINDOW_SIZE // 4
            )

    def _draw_hud(self) -> None:
        """Draw the line at the top of the window."""
        texts = [
            f"Score {self._engine.rules.score}",
            f"Lives {self._engine.lives}",
            f"Level {self._level}",
            f"Time {ceil(self._engine.time_left)}",
        ]
        width = WINDOW_SIZE // len(texts)
        for i, text in enumerate(texts):
            self._gfx.draw_text(text, width * i + width // 2, 30, 36, WHITE)

    def _draw_cheats(self) -> None:
        """Draw the cheat keys at the bottom, in yellow when they are on."""
        cheats = self._cheats
        texts = [
            ("I invincible", cheats.invincible),
            ("F freeze", cheats.frozen_ghosts),
            ("G go fast", cheats.fast_player),
            ("T stop time", cheats.stopped_clock),
            ("L more lives", False),
            ("N next level", False),
        ]
        width = WINDOW_SIZE // len(texts)
        for i, (text, is_on) in enumerate(texts):
            color = YELLOW if is_on else WHITE
            self._gfx.draw_text(
                text, width * i + width // 2, WINDOW_SIZE - 25, 24, color
            )

    def _fit_maze(self) -> None:
        """Choose the biggest cells that fit, and centre the maze."""
        maze = self._engine.maze
        width = len(maze[0])
        height = len(maze)
        self._cell_size = (WINDOW_SIZE - 2 * MARGIN) // max(width, height)
        self._left = (WINDOW_SIZE - width * self._cell_size) // 2
        self._top = (WINDOW_SIZE - height * self._cell_size) // 2
        self._gfx.set_cell_size(self._cell_size)

    def _draw_maze(self) -> None:
        """Draw the walls of every cell."""
        maze = self._engine.maze
        for y in range(len(maze)):
            for x in range(len(maze[y])):
                self._draw_cell(x, y)

    def _draw_cell(self, x: int, y: int) -> None:
        """Draw the walls of one cell."""
        maze = self._engine.maze
        left = self._left + x * self._cell_size
        top = self._top + y * self._cell_size
        right = left + self._cell_size
        bottom = top + self._cell_size

        if has_wall(maze, x, y, Side.NORTH):
            self._gfx.draw_flat_wall(left, top)
        if has_wall(maze, x, y, Side.SOUTH):
            self._gfx.draw_flat_wall(left, bottom)
        if has_wall(maze, x, y, Side.WEST):
            self._gfx.draw_tall_wall(left, top)
        if has_wall(maze, x, y, Side.EAST):
            self._gfx.draw_tall_wall(right, top)

    def _center(self, x: float, y: float) -> tuple[int, int]:
        """Return the middle of a cell, in pixels."""
        half = self._cell_size / 2
        center_x = round(self._left + x * self._cell_size + half)
        center_y = round(self._top + y * self._cell_size + half)
        return center_x, center_y

    def _draw_pacgums(self) -> None:
        """Draw the dots that are not eaten yet."""
        for x, y in self._engine.rules.pacgums:
            self._gfx.draw_dot(*self._center(x, y))
        for x, y in self._engine.rules.super_pacgums:
            self._gfx.draw_picture("big_dot", *self._center(x, y))

    def _frame(self, per_second: int, count: int) -> int:
        """Return which image of an animation to show now."""
        return int(self._time * per_second) % count

    def _draw_player(self) -> None:
        """Draw Pac-Man, with a moving mouth when he moves."""
        player = self._engine.player
        mouth = 1
        if player.is_moving():
            mouth = [0, 1, 2, 1][self._frame(16, 4)]
        name = f"pacman_{player.facing.name}_{mouth}"
        self._gfx.draw_picture(name, *self._center(*player.position()))

    def _draw_ghosts(self) -> None:
        """Draw each ghost as its mode requires."""
        feet = self._frame(6, 2)
        for number, ghost in enumerate(self._engine.ghosts):
            position: tuple[float, float] = ghost.position()
            if ghost.mode == Mode.EATEN:
                # Its eyes wait in the corner where it will come back.
                name = f"eyes_{Side.SOUTH.name}"
                position = ghost.home
            elif ghost.is_recovering() and self._frame(4, 2) == 0:
                name = f"recovering_{feet}"
            elif ghost.mode == Mode.EDIBLE:
                name = f"scared_{feet}"
            else:
                name = f"ghost_{number}_{ghost.facing.name}_{feet}"
            self._gfx.draw_picture(name, *self._center(*position))
