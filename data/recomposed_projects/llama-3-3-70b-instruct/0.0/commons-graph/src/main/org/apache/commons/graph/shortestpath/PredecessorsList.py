from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Protocol
from typing import TypeVar, Generic

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Dict

V = TypeVar("V")
from typing import Callable, TypeVar

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Dict

V = TypeVar("V")
WE = TypeVar("WE")
W = TypeVar("W")
# Imports End


class PredecessorsList:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __weightOperations: "Monoid" = None
    __weightedEdges: Generic[WE, W] = None
    __predecessors: Dict[V, V] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightOperations: "Monoid",
        weightedEdges: Callable[[WE], W],
    ) -> None:
        pass

    def addPredecessor(
        self, tail: Iterable[TypeVar("V")], head: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def buildPath0(
        self, source: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def buildPath1(
        self,
        source: Iterable[TypeVar("V")],
        touch: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
        backwardsList: Dict[V, V],
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def isEmpty(self) -> bool:
        pass

    # Class Methods End
