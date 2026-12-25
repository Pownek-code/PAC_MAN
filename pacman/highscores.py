MAX_SCORES = 10
MAX_NAME_LENGTH = 10


class Highscores:
    """The ten best scores, from the best to the worst."""

    def __init__(self) -> None:
        self.entries: list[tuple[str, int]] = []

    def add(self, name: str, score: int) -> None:
        """Add a score, and forget the ones after the tenth."""
        self.entries.append((name, score))
        self.entries.sort(key=lambda entry: entry[1], reverse=True)
        del self.entries[MAX_SCORES:]


def is_allowed(character: str) -> bool:
    """Return True for the characters a name may contain."""
    return character.isascii() and (character.isalnum() or character == " ")
