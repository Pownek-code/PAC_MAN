from pacman.engine.engine import Engine, Status
from pacman.engine.ghost import Mode
from pacman.gfx import (
    CYAN, ORANGE, PALE_BLUE, PINK, RED, WHITE, WINDOW_SIZE, YELLOW, Key, Press
)
from pacman.maze import Maze, Side, has_wall
from pacman.scenes.base import Context, Scene
from pacman.scenes.end import EndScene
from pacman.scenes.pause import PauseScene

MARGIN = 60  # smallest empty space around the maze, in pixels
LEVEL = 1
GHOST_COLORS = [RED, PINK, CYAN, ORANGE]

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
    """The level: it sends the keys to the engine and draws the world."""

    def __init__(self, context: Context, maze: Maze) -> None:
        super().__init__(context)
        self._engine = Engine(maze, context.config)
        self._fit_maze()

    def handle_key(self, key: Press) -> None:
        """Turn the player, or pause."""
        if isinstance(key, str):
            key = key.lower()
        if key in (Key.ESCAPE, "p"):
            self._stack.push(PauseScene(self._context, self))
        elif key in DIRECTIONS:
            self._engine.turn(DIRECTIONS[key])

    def update(self, step: float) -> None:
        """Move the world forward, and end the game when it is over."""
        self._engine.update(step)
        if self._engine.status != Status.PLAYING:
            won = self._engine.status == Status.WON
            score = self._engine.rules.score
            self._stack.replace(EndScene(self._context, won, score))

    def draw(self) -> None:
        """Draw the maze, the dots, the characters and the score."""
        self._draw_maze()
        self._draw_pacgums()
        self._draw_player()
        self._draw_ghosts()
        self._draw_hud()

    def _draw_hud(self) -> None:
        """Draw the line at the top of the window."""
        score = f"Score {self._engine.rules.score}"
        lives = f"Lives {self._engine.lives}"
        self._gfx.draw_text(score, WINDOW_SIZE // 5, 30, 36, WHITE)
        self._gfx.draw_text(lives, WINDOW_SIZE // 2, 30, 36, WHITE)
        self._gfx.draw_text(
            f"Level {LEVEL}", WINDOW_SIZE * 4 // 5, 30, 36, WHITE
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
        maze = self._engine.maze
        for y in range(len(maze)):
            for x in range(len(maze[y])):
                self._draw_cell(x, y)

    def _draw_cell(self, x: int, y: int) -> None:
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
        half = self._cell_size / 2
        center_x = round(self._left + x * self._cell_size + half)
        center_y = round(self._top + y * self._cell_size + half)
        return center_x, center_y

    def _draw_pacgums(self) -> None:
        for x, y in self._engine.rules.pacgums:
            self._gfx.draw_dot(*self._center(x, y))
        for x, y in self._engine.rules.super_pacgums:
            self._gfx.draw_big_dot(*self._center(x, y))

    def _draw_player(self) -> None:
        center = self._center(*self._engine.player.position())
        self._gfx.draw_square(YELLOW, *center)

    def _draw_ghosts(self) -> None:
        for ghost, color in zip(self._engine.ghosts, GHOST_COLORS):
            if ghost.mode == Mode.EATEN:
                continue
            if ghost.mode == Mode.EDIBLE:
                color = PALE_BLUE
            self._gfx.draw_square(color, *self._center(*ghost.position()))
