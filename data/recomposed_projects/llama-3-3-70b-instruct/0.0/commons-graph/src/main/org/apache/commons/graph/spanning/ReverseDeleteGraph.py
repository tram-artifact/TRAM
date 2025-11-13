from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import Collection, TypeVar
from typing import TypeVar, Iterable
from typing import Iterable, TypeVar

V = TypeVar("V")
from typing import List, TypeVar

# Imports End


class ReverseDeleteGraph:

    # Class Fields Begin
    __serialVersionUID: int = None
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __sortedEdge: Collection[TypeVar("WE")] = None
    __visitedEdge: Collection[TypeVar("WE")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        sortedEdge: Collection[TypeVar("WE")],
        visitedEdge: Collection[TypeVar("WE")],
    ) -> None:
        pass

    def containsEdge(self, e: object) -> bool:
        pass

    def containsVertex(self, v: Iterable[TypeVar("V")]) -> bool:
        pass

    def getConnectedVertices(self, v: Iterable[TypeVar("V")]) -> Iterable[V]:
        pass

    def getDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    def getEdge(
        self, source: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> object:
        pass

    def getEdges(self) -> list:
        pass

    def getOrder(self) -> int:
        pass

    def getSize(self) -> int:
        pass

    def getVertices0(self) -> Iterable[TypeVar("V")]:
        pass

    def getVertices1(self, e: object) -> "VertexPair":
        pass

    # Class Methods End
