from pacman.engine.engine import Engine
from pacman.engine.ghost import Mode
from pacman.gfx import (
    CYAN, ORANGE, PALE_BLUE, PINK, RED, WINDOW_SIZE, YELLOW, Gfx
)
from pacman.maze import SMALL_MAZE, Side, has_wall

STEP = 1 / 60
MAX_FRAME_TIME = 0.25
MARGIN = 40  # smallest empty space around the maze, in pixels
START = (4, 4)
GHOST_COLORS = [RED, PINK, CYAN, ORANGE]


class App:
    def __init__(self, gfx: Gfx) -> None:
        self._gfx = gfx
        self._engine = Engine(SMALL_MAZE, START)
        self._fit_maze()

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

    def _update(self) -> None:
        engine = self._engine
        before = (engine.rules.score, engine.lives, engine.status)
        engine.update(STEP)
        if (engine.rules.score, engine.lives, engine.status) != before:
            print(
                "Score:", engine.rules.score,
                "Lives:", engine.lives,
                engine.status.value,
            )

    def run(self) -> None:
        running = True
        dt = 0.0
        saved_time = 0.0
        while running:
            wants_quit, pressed = self._gfx.read_input()
            if wants_quit:
                running = False
            for side in pressed:
                self._engine.turn(side)

            saved_time += min(dt, MAX_FRAME_TIME)
            while saved_time >= STEP:
                self._update()
                saved_time -= STEP

            self._gfx.clear((0, 0, 0))
            self._draw_maze()
            self._draw_pacgums()
            self._draw_player()
            self._draw_ghosts()
            self._gfx.present()
            dt = self._gfx.tick(120) / 1000

        self._gfx.close()
