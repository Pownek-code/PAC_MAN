"""The pictures of the game, drawn with letters.

Each letter is one pixel, and COLORS gives its colour. A dot is a hole: we
see what is behind.
"""

from pacman.maze import Side

COLORS = {
    "Y": (255, 255, 0),
    "R": (255, 0, 0),
    "P": (255, 184, 255),
    "C": (0, 255, 255),
    "O": (255, 184, 82),
    "W": (255, 255, 255),
    "E": (33, 33, 255),  # eyes
    "F": (70, 90, 255),  # a frightened ghost
    "D": (255, 184, 151),  # dots
}

GHOST_LETTERS = ["R", "P", "C", "O"]

PACMAN_CLOSED = """\
.....YYYY.....
...YYYYYYYY...
..YYYYYYYYYY..
.YYYYYYYYYYYY.
.YYYYYYYYYYYY.
YYYYYYYYYYYYYY
YYYYYYYYYYYYYY
YYYYYYYYYYYYYY
YYYYYYYYYYYYYY
.YYYYYYYYYYYY.
.YYYYYYYYYYYY.
..YYYYYYYYYY..
...YYYYYYYY...
.....YYYY.....
"""

PACMAN_HALF = """\
.....YYYY.....
...YYYYYYYY...
..YYYYYYYYYY..
.YYYYYYYYYYYY.
.YYYYYYYYYY...
YYYYYYYYY.....
YYYYYYY.......
YYYYYYY.......
YYYYYYYYY.....
.YYYYYYYYYY...
.YYYYYYYYYYYY.
..YYYYYYYYYY..
...YYYYYYYY...
.....YYYY.....
"""

PACMAN_OPEN = """\
.....YYYY.....
...YYYYYYYY...
..YYYYYYYY....
.YYYYYYYY.....
.YYYYYYY......
YYYYYYY.......
YYYYYY........
YYYYYY........
YYYYYYY.......
.YYYYYYY......
.YYYYYYYY.....
..YYYYYYYY....
...YYYYYYYY...
.....YYYY.....
"""

# "B" is the body: it is replaced by the letter of each ghost.
GHOST_BODY = """\
.....BBBB.....
...BBBBBBBB...
..BBBBBBBBBB..
.BBBBBBBBBBBB.
.BBBBBBBBBBBB.
.BBBBBBBBBBBB.
BBBBBBBBBBBBBB
BBBBBBBBBBBBBB
BBBBBBBBBBBBBB
BBBBBBBBBBBBBB
BBBBBBBBBBBBBB
BBBBBBBBBBBBBB
"""
GHOST_FEET = [
    "BB.BBB..BBB.BB\nB...BB..BB...B\n",
    "BBBB.BBBB.BBBB\n.BB...BB...BB.\n",
]

SCARED_FACE = """\
..............
..............
..............
..............
..............
....WW..WW....
....WW..WW....
..............
..............
..WW..WW..WW..
.W..WW..WW..W.
..............
..............
..............
"""

BIG_DOT = """\
..DDDD..
.DDDDDD.
DDDDDDDD
DDDDDDDD
DDDDDDDD
DDDDDDDD
.DDDDDD.
..DDDD..
"""


def make_pictures() -> dict[str, str]:
    """Return every picture of the game, by name."""
    pictures = {"big_dot": BIG_DOT}

    for frame, east in enumerate([PACMAN_CLOSED, PACMAN_HALF, PACMAN_OPEN]):
        west = _mirror(east)
        pictures[f"pacman_{Side.EAST.name}_{frame}"] = east
        pictures[f"pacman_{Side.WEST.name}_{frame}"] = west
        pictures[f"pacman_{Side.SOUTH.name}_{frame}"] = _swap_x_y(east)
        pictures[f"pacman_{Side.NORTH.name}_{frame}"] = _flip(_swap_x_y(east))

    for frame, feet in enumerate(GHOST_FEET):
        body = GHOST_BODY + feet
        for number, letter in enumerate(GHOST_LETTERS):
            colored = body.replace("B", letter)
            for side in Side:
                name = f"ghost_{number}_{side.name}_{frame}"
                pictures[name] = _put_over(_eyes(side), colored)
        blue = body.replace("B", "F")
        white = body.replace("B", "W")
        red_face = SCARED_FACE.replace("W", "R")
        pictures[f"scared_{frame}"] = _put_over(SCARED_FACE, blue)
        pictures[f"recovering_{frame}"] = _put_over(red_face, white)

    for side in Side:
        pictures[f"eyes_{side.name}"] = _eyes(side)
    return pictures


def _eyes(side: Side) -> str:
    """Return two eyes that look in a direction."""
    shift_x, shift_y = {
        Side.NORTH: (0, -1),
        Side.EAST: (1, 0),
        Side.SOUTH: (0, 1),
        Side.WEST: (-1, 0),
    }[side]
    rows = [["."] * 14 for _ in range(14)]
    for left in (2, 8):
        for y in range(5):
            for x in range(4):
                if x in (1, 2) or y in (1, 2, 3):  # no corners
                    rows[3 + y + shift_y][left + x + shift_x] = "W"
        for y in range(2):
            for x in range(2):
                pupil_x = left + 1 + x + 2 * shift_x
                pupil_y = 3 + 1 + y + 2 * shift_y + (shift_y == 0)
                rows[pupil_y][pupil_x] = "E"
    return "\n".join("".join(row) for row in rows)


def _mirror(picture: str) -> str:
    """Swap the left and the right of a picture."""
    return "\n".join(row[::-1] for row in picture.split())


def _flip(picture: str) -> str:
    """Swap the top and the bottom of a picture."""
    return "\n".join(picture.split()[::-1])


def _swap_x_y(picture: str) -> str:
    """Turn the lines of a picture into columns."""
    return "\n".join("".join(column) for column in zip(*picture.split()))


def _put_over(top: str, bottom: str) -> str:
    """Put a picture over another one, which shows through the holes."""
    rows = []
    for top_row, bottom_row in zip(top.split(), bottom.split()):
        rows.append("".join(
            below if above == "." else above
            for above, below in zip(top_row, bottom_row)
        ))
    return "\n".join(rows)
