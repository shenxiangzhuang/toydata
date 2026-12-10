from typing import Protocol, Self


class Empty(Exception):
    pass


class Comparable(Protocol):
    """Keys in ordered containers must support comparison with their own type."""

    def __lt__(self, other: Self, /) -> bool: ...
