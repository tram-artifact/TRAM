from __future__ import annotations

# Imports Begin
from typing import TypeVar, Dict

V = TypeVar("V")
WE = TypeVar("WE")
from typing import TypeVar, Generic

W = TypeVar("W")
from typing import TypeVar, Iterable
from typing import Callable, TypeVar

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Any
from typing import TypeVar, Generic

V = TypeVar("V")
# Imports End


class ShortestEdges:

    # Class Fields Begin
    __predecessors: Dict[V, WE] = None
    __weightOperations: Generic[W] = None
    __weightedEdges: Generic[TypeVar("WE"), TypeVar("W")] = None
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __source: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __addEdgeIgnoringExceptions(
        vertex: Iterable[TypeVar("V")],
        spanningTree: Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")],
    ) -> None:
        pass

    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        source: Iterable[TypeVar("V")],
        weightOperations: Generic[W],
        weightedEdges: Callable[[WE], W],
    ) -> None:
        pass

    def addPredecessor(self, tail: Iterable[TypeVar("V")], head: object) -> None:
        pass

    def compare(self, left: Any, right: Iterable[TypeVar("V")]) -> int:
        pass

    def createSpanningTree(self) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def getWeight(self, vertex: Iterable[TypeVar("V")]) -> float:
        pass

    def hasWeight(self, vertex: Iterable[TypeVar("V")]) -> bool:
        pass

    def isEmpty(self) -> bool:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
