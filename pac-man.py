import sys

from pacman.app import App
from pacman.config import load_config
from pacman.gfx import Gfx


def main() -> int:
    """Start the game. Return 0 if all went well, 1 otherwise."""
    if len(sys.argv) != 2 or not sys.argv[1].lower().endswith(".json"):
        print("Usage: python3 pac-man.py config.json", file=sys.stderr)
        return 1
    try:
        config = load_config(sys.argv[1])
        App(Gfx(), config).run()
    except KeyboardInterrupt:
        print("\nStopped.")
    except Exception as error:  # last safety net: never show a traceback
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
