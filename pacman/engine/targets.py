"""Where each ghost wants to go. This is what makes them different."""

import random
from collections.abc import Callable

from pacman.engine.player import Player
from pacman.maze import Cell

AMBUSH_DISTANCE = 4
SHY_DISTANCE = 4

# Takes the player, the ghost's cell and the ghost's home.
Target = Callable[[Player, Cell, Cell], Cell]

# The maze package resets Python's shared random numbers, so use our own.
_random = random.Random()


def chase(player: Player, cell: Cell, home: Cell) -> Cell:
    """Blinky: go straight to the player."""
    return player.nearest_cell()


def ambush(player: Player, cell: Cell, home: Cell) -> Cell:
    """Pinky: go in front of the player, to block the way."""
    return player.cell_ahead(AMBUSH_DISTANCE)


def surprise(player: Player, cell: Cell, home: Cell) -> Cell:
    """Inky: go to the player or home, nobody knows which."""
    return _random.choice([player.nearest_cell(), home])


def shy(player: Player, cell: Cell, home: Cell) -> Cell:
    """Clyde: chase from far away, but go home when too close."""
    x, y = player.nearest_cell()
    if abs(x - cell[0]) + abs(y - cell[1]) > SHY_DISTANCE:
        return x, y
    return home
