import os
import sys

from pacman.app import App
from pacman.config import load_config
from pacman.gfx import Gfx


def config_path() -> str | None:
    """Return the config file to use, or None if the command is wrong."""
    arguments = sys.argv[1:]
    if not arguments and getattr(sys, "frozen", False):
        # The packaged game is started with a double click, without argument:
        # work in its own folder, where its config.json is.
        os.chdir(os.path.dirname(sys.executable))
        return "config.json"
    if len(arguments) == 1 and arguments[0].lower().endswith(".json"):
        return arguments[0]
    return None


def main() -> int:
    """Start the game. Return 0 if all went well, 1 otherwise."""
    try:
        path = config_path()
        if path is None:
            print("Usage: python3 pac-man.py config.json", file=sys.stderr)
            return 1
        App(Gfx(), load_config(path)).run()
    except KeyboardInterrupt:
        print("\nStopped.")
    except Exception as error:  # last safety net: never show a traceback
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
