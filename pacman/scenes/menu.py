from pacman.gfx import WINDOW_SIZE, YELLOW, Press
from pacman.generator import MazeError, generate_maze
from pacman.scenes.base import Context, Scene
from pacman.scenes.game import GameScene
from pacman.scenes.options import Options
from pacman.scenes.text import TextScene

INSTRUCTIONS = [
    "Move: arrow keys or WASD",
    "Pause: Escape or P",
    "",
    "Eat every dot to win the level.",
    "Ghosts take one of your lives.",
    "A big dot makes them edible for a while:",
    "then it is your turn to chase them!",
]


class MenuScene(Scene):
    """The main menu, always at the bottom of the stack."""

    def __init__(self, context: Context) -> None:
        super().__init__(context)
        self._options = Options([
            ("Start game", self._start),
            ("Highscores", self._show_highscores),
            ("Instructions", self._show_instructions),
            ("Exit", self._stack.clear),
        ])

    def handle_key(self, key: Press) -> None:
        """Let the options react."""
        self._options.handle_key(key)

    def draw(self) -> None:
        """Draw the title and the options."""
        self._gfx.draw_text("PAC-MAN", WINDOW_SIZE // 2, 200, 110, YELLOW)
        self._options.draw(self._gfx, 400)

    def _start(self) -> None:
        config = self._context.config
        level = config.level[0]
        try:
            maze = generate_maze(level.width, level.height, config.seed)
        except MazeError as error:
            print(f"Error: {error}")
            self._stack.push(
                TextScene(self._context, "Cannot start", [str(error)])
            )
            return
        self._stack.push(GameScene(self._context, maze))

    def _show_highscores(self) -> None:
        lines = [
            f"{rank}.  {name}  -  {score}"
            for rank, (name, score) in enumerate(
                self._context.highscores.entries, start=1
            )
        ]
        self._stack.push(
            TextScene(self._context, "Highscores", lines or ["No score yet"])
        )

    def _show_instructions(self) -> None:
        self._stack.push(
            TextScene(self._context, "Instructions", INSTRUCTIONS)
        )
