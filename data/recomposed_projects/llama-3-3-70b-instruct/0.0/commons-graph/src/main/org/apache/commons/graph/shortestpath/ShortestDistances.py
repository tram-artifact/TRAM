from __future__ import annotations

# Imports Begin
from typing import TypeVar, Dict

V = TypeVar("V")
W = TypeVar("W")
from typing import TypeVar, Generic

W = TypeVar("W")
from typing import Any
from typing import TypeVar, Iterable
from typing import TypeVar, Callable

# Imports End


class ShortestDistances:

    # Class Fields Begin
    __distances: Dict[V, W] = None
    __weightOperations: Generic[W] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, weightOperations: Generic[W]) -> None:
        pass

    def alreadyVisited(self, vertex: Any) -> bool:
        pass

    def compare(
        self, left: Iterable[TypeVar("V")], right: Iterable[TypeVar("V")]
    ) -> int:
        pass

    def getWeight(self, vertex: Iterable[TypeVar("V")]) -> float:
        pass

    def setWeight(self, vertex: Iterable[TypeVar("V")], distance: float) -> None:
        pass

    # Class Methods End
