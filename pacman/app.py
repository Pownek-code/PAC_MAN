from pacman.gfx import CELL_SIZE, SQUARE_SIZE, Gfx
from pacman.maze import SMALL_MAZE, Side, has_wall

STEP = 1 / 60
MAX_FRAME_TIME = 0.25
MAZE_LEFT = 100
MAZE_TOP = 100


class App:
    def __init__(self, gfx: Gfx) -> None:
        self._gfx = gfx
        self._maze = SMALL_MAZE
        self._x = 1
        self._y = 1

    def _draw_maze(self) -> None:
        for y in range(len(self._maze)):
            for x in range(len(self._maze[y])):
                self._draw_cell(x, y)

    def _draw_cell(self, x: int, y: int) -> None:
        left = MAZE_LEFT + x * CELL_SIZE
        top = MAZE_TOP + y * CELL_SIZE
        right = left + CELL_SIZE
        bottom = top + CELL_SIZE

        if has_wall(self._maze, x, y, Side.NORTH):
            self._gfx.draw_flat_wall(left, top)
        if has_wall(self._maze, x, y, Side.SOUTH):
            self._gfx.draw_flat_wall(left, bottom)
        if has_wall(self._maze, x, y, Side.WEST):
            self._gfx.draw_tall_wall(left, top)
        if has_wall(self._maze, x, y, Side.EAST):
            self._gfx.draw_tall_wall(right, top)

    def _draw_player(self) -> None:
        center_x = MAZE_LEFT + self._x * CELL_SIZE + CELL_SIZE // 2
        center_y = MAZE_TOP + self._y * CELL_SIZE + CELL_SIZE // 2
        half = SQUARE_SIZE // 2
        self._gfx.draw_square(center_x - half, center_y - half)

    def run(self) -> None:
        running = True
        dt = 0.0
        saved_time = 0.0
        while running:
            if self._gfx.quit_requested():
                running = False

            saved_time += min(dt, MAX_FRAME_TIME)
            while saved_time >= STEP:
                saved_time -= STEP

            self._gfx.clear((0, 0, 0))
            self._draw_maze()
            self._draw_player()
            self._gfx.present()
            dt = self._gfx.tick(120) / 1000

        self._gfx.close()
