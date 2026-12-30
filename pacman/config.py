import json
import os
import sys
from dataclasses import dataclass, field

COMMENTS = ("#", "//")  # how a comment line can start

DEFAULT_SIZE = 15
MIN_LEVELS = 10


@dataclass
class Level:
    """The size of one maze, in cells."""

    width: int = DEFAULT_SIZE
    height: int = DEFAULT_SIZE


@dataclass
class Config:
    """The settings of the game. These values are the defaults."""

    lives: int = 3
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 150  # seconds
    highscore_filename: str = "highscores.json"
    level: list[Level] = field(
        default_factory=lambda: [Level() for _ in range(MIN_LEVELS)]
    )


# The smallest and biggest value allowed for each number.
LIMITS = {
    "lives": (1, 99),
    "points_per_pacgum": (0, 10_000),
    "points_per_super_pacgum": (0, 10_000),
    "points_per_ghost": (0, 10_000),
    "seed": (1, 1_000_000_000),  # 0 would mean random for the maze package
    "level_max_time": (10, 3600),
}
SIZE_LIMITS = (5, 30)


def load_config(path: str) -> Config:
    """Read the settings. Anything wrong is replaced, with a message."""
    config = Config()
    values = _read_file(path)
    if values is None:
        _warn("using the default settings")
        return config

    for name, (low, high) in LIMITS.items():
        default = getattr(config, name)
        setattr(config, name, _number(values, name, default, low, high))
    config.level = _levels(values, config.level)
    config.highscore_filename = _filename(
        values, config.highscore_filename, path
    )

    for name in values:
        if not hasattr(config, name):
            _warn(f"unknown key '{name}' ignored")
    return config


def _read_file(path: str) -> dict[str, object] | None:
    """Return what the file contains, or None if it can't be used."""
    try:
        with open(path, encoding="utf-8-sig") as file:
            lines = file.read().splitlines()
        # A comment becomes an empty line, so line numbers stay right.
        kept = [
            "" if line.lstrip().startswith(COMMENTS) else line
            for line in lines
        ]
        values = json.loads("\n".join(kept))
    except OSError as error:
        _warn(f"cannot read '{path}': {error.strerror}")
        return None
    except (ValueError, RecursionError) as error:
        _warn(f"'{path}' is not valid JSON: {error}")
        return None
    if not isinstance(values, dict):
        _warn(f"'{path}' must contain an object: {{ ... }}")
        return None
    return values


def _number(
    values: dict[str, object],
    name: str,
    default: int,
    low: int,
    high: int,
    where: str = "",
) -> int:
    """Return a whole number between low and high, whatever was written."""
    label = f"{where}'{name}'"
    if name not in values:
        _warn(f"{label} is missing, using {default}")
        return default
    value = values[name]
    # In Python, True is also an int, so it must be refused by hand.
    if not isinstance(value, int) or isinstance(value, bool):
        _warn(f"{label} must be a whole number, using {default}")
        return default
    if value < low or value > high:
        closest = max(low, min(value, high))
        _warn(f"{label} must be from {low} to {high}, using {closest}")
        return closest
    return value


def _levels(values: dict[str, object], default: list[Level]) -> list[Level]:
    """Return the size of each level."""
    items = values.get("level")
    if not isinstance(items, list) or not items:
        _warn(f"'level' must be a list, using {len(default)} default levels")
        return default
    levels = []
    for number, item in enumerate(items, start=1):
        where = f"level {number}: "
        if not isinstance(item, dict):
            _warn(f"{where}must be an object, using the default size")
            levels.append(Level())
            continue
        levels.append(Level(
            _number(item, "width", DEFAULT_SIZE, *SIZE_LIMITS, where),
            _number(item, "height", DEFAULT_SIZE, *SIZE_LIMITS, where),
        ))
    missing = MIN_LEVELS - len(levels)
    if missing > 0:
        _warn(f"at least {MIN_LEVELS} levels required, adding {missing}")
        levels.extend(Level() for _ in range(missing))
    return levels


def _filename(values: dict[str, object], default: str, path: str) -> str:
    """Return the highscore file, which can't be the config file itself."""
    value = values.get("highscore_filename")
    if (
        not isinstance(value, str)
        or not value.lower().endswith(".json")
        or "\0" in value
        or os.path.realpath(value) == os.path.realpath(path)
    ):
        _warn(
            "'highscore_filename' must be the name of another .json file, "
            f"using '{default}'"
        )
        return default
    return value


def _warn(message: str) -> None:
    """Print a message about the config file."""
    print(f"Config: {message}", file=sys.stderr)
