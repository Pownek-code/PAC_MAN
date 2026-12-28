from pacman.gfx import DEFAULT_CELL_SIZE, WINDOW_SIZE, YELLOW, Press
from pacman.generator import MazeError
from pacman.scenes.base import Context, Scene
from pacman.scenes.game import GameScene
from pacman.scenes.options import Options
from pacman.scenes.text import TextScene

CHASE_SPEED = 150  # pixels per second

INSTRUCTIONS = [
    "Move: arrow keys or WASD",
    "Pause: Escape or P",
    "Cheat mode: C",
    "",
    "Eat every dot to win the level.",
    "Ghosts take one of your lives,",
    "and so does the clock when it reaches 0.",
    "A big dot makes them edible for a while:",
    "then it is your turn to chase them!",
]


class MenuScene(Scene):
    """The main menu, always at the bottom of the stack."""

    def __init__(self, context: Context) -> None:
        """Prepare the choices of the menu."""
        super().__init__(context)
        self._time = 0.0
        self._options = Options([
            ("Start game", self._start),
            ("Highscores", self._show_highscores),
            ("Instructions", self._show_instructions),
            ("Exit", self._stack.clear),
        ])

    def handle_key(self, key: Press) -> None:
        """Let the options react."""
        self._options.handle_key(key)

    def update(self, step: float) -> None:
        """Let time pass, for the animation."""
        self._time += step

    def draw(self) -> None:
        """Draw the title and the options."""
        # The last level may have left smaller images.
        self._gfx.set_cell_size(DEFAULT_CELL_SIZE)
        self._gfx.draw_text("PAC-MAN", WINDOW_SIZE // 2, 200, 110, YELLOW)
        self._options.draw(self._gfx, 400)
        self._draw_chase()

    def _draw_chase(self) -> None:
        """Draw Pac-Man crossing the window, with the ghosts behind him."""
        distance = CHASE_SPEED * self._time
        x = round(distance % (WINDOW_SIZE + 400)) - 50
        mouth = [0, 1, 2, 1][int(self._time * 16) % 4]
        feet = int(self._time * 6) % 2
        self._gfx.draw_picture(f"pacman_EAST_{mouth}", x, 300)
        for number in range(4):
            self._gfx.draw_picture(
                f"ghost_{number}_EAST_{feet}", x - 90 - 60 * number, 300
            )

    def _start(self) -> None:
        """Open a new game, or explain why it can't start."""
        try:
            game = GameScene(self._context)
        except MazeError as error:
            print(f"Error: {error}")
            self._stack.push(
                TextScene(self._context, "Cannot start", [str(error)])
            )
            return
        self._stack.push(game)

    def _show_highscores(self) -> None:
        """Open the list of the ten best scores."""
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
        """Open the controls and the rules."""
        self._stack.push(
            TextScene(self._context, "Instructions", INSTRUCTIONS)
        )
