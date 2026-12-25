from dataclasses import dataclass


@dataclass
class Cheats:
    """What is switched on, to test the game easily."""

    invincible: bool = False
    frozen_ghosts: bool = False
    fast_player: bool = False
    stopped_clock: bool = False
