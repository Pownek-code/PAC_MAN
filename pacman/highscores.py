import json
import os
import sys

MAX_SCORES = 10
MAX_NAME_LENGTH = 10


class Highscores:
    """The ten best scores, from the best to the worst, kept in a file."""

    def __init__(self, filename: str) -> None:
        """Load the scores already saved in the file."""
        self._filename = filename
        self.entries: list[tuple[str, int]] = []
        self._load()

    def add(self, name: str, score: int) -> None:
        """Add a score, forget the ones after the tenth, and save."""
        self.entries.append((name, score))
        self._keep_best()
        self._save()

    def _keep_best(self) -> None:
        """Sort the scores and forget the ones after the tenth."""
        self.entries.sort(key=lambda entry: entry[1], reverse=True)
        del self.entries[MAX_SCORES:]

    def _load(self) -> None:
        """Read the file. Entries that make no sense are left out."""
        try:
            with open(self._filename, encoding="utf-8") as file:
                items = json.load(file)
        except FileNotFoundError:
            return  # normal the first time
        except OSError as error:
            _warn(f"cannot read '{self._filename}': {error.strerror}")
            return
        except (ValueError, RecursionError) as error:
            _warn(f"'{self._filename}' is not valid JSON: {error}")
            self._set_aside()
            return
        if not isinstance(items, list):
            _warn(f"'{self._filename}' must contain a list")
            self._set_aside()
            return
        for item in items:
            entry = _read_entry(item)
            if entry is None:
                _warn(f"wrong entry ignored in '{self._filename}'")
            else:
                self.entries.append(entry)
        self._keep_best()

    def _set_aside(self) -> None:
        """Rename an unusable file, so that saving doesn't erase it."""
        try:
            os.replace(self._filename, self._filename + ".broken")
        except OSError as error:
            _warn(f"cannot rename '{self._filename}': {error.strerror}")

    def _save(self) -> None:
        """Write a new file first, then swap it with the old one.

        If the program stops in the middle, the old file is still whole.
        """
        items = [
            {"name": name, "score": score} for name, score in self.entries
        ]
        new_file = self._filename + ".new"
        try:
            with open(new_file, "w", encoding="utf-8") as file:
                json.dump(items, file, indent=4)
            os.replace(new_file, self._filename)
        except OSError as error:
            _warn(f"cannot save '{self._filename}': {error.strerror}")


def is_allowed(character: str) -> bool:
    """Return True for the characters a name may contain."""
    return character.isascii() and (character.isalnum() or character == " ")


def _read_entry(item: object) -> tuple[str, int] | None:
    """Return the name and score, or None if one of them is wrong."""
    if not isinstance(item, dict):
        return None
    name, score = item.get("name"), item.get("score")
    if not isinstance(name, str) or not name.strip():
        return None
    if len(name) > MAX_NAME_LENGTH or not all(map(is_allowed, name)):
        return None
    if not isinstance(score, int) or isinstance(score, bool) or score < 0:
        return None
    return name, score


def _warn(message: str) -> None:
    """Print a message about the highscore file."""
    print(f"Highscores: {message}", file=sys.stderr)
