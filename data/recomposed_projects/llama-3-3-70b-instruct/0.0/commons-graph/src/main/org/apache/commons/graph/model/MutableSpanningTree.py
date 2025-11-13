from __future__ import annotations

# Imports Begin
from typing import TypeVar, Protocol
from typing import TypeVar, Generic

WE = TypeVar("WE")
W = TypeVar("W")
from typing import Callable, TypeVar

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Iterable

# Imports End


class MutableSpanningTree:

    # Class Fields Begin
    __serialVersionUID: int = None
    __weightOperations: "Monoid" = None
    __weightedEdges: Generic[WE, W] = None
    __weight: float = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, weightOperations: "Monoid", weightedEdges: Callable[[WE], W]
    ) -> None:
        pass

    def _decorateAddEdge(
        self, head: Iterable[TypeVar("V")], e: object, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def _decorateRemoveEdge(self, e: object) -> None:
        pass

    def getWeight(self) -> float:
        pass

    # Class Methods End
