from __future__ import annotations

# Imports Begin
from typing import TypeVar, Callable
from typing import TypeVar, Generic
from typing import TypeVar, Callable

W = TypeVar("W")
from typing import Callable

# Imports End


class WeightedEdgesComparator:

    # Class Fields Begin
    __weightComparator: Callable[[TypeVar("W"), TypeVar("W")], int] = None
    __weightedEdges: Generic[TypeVar("WE"), TypeVar("W")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        weightComparator: Callable[[W, W], int],
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
    ) -> None:
        pass

    def compare(self, o1: object, o2: object) -> int:
        pass

    # Class Methods End
