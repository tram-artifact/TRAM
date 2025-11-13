from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Iterable
from typing import TypeVar, Callable

# Imports End


class Heuristic(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def applyHeuristic(
        self, current: Iterable[TypeVar("V")], goal: Iterable[TypeVar("V")]
    ) -> Callable[[TypeVar("V"), TypeVar("V")], TypeVar("W")]:
        pass

    # Class Methods End
