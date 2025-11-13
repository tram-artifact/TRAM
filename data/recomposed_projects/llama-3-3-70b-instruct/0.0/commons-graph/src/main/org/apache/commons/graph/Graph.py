from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Iterable
from typing import Iterable, TypeVar

V = TypeVar("V")
from typing import TypeVar, Generic

V = TypeVar("V")
# Imports End


class Graph(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def containsEdge(self, e: Any) -> bool:
        pass

    def containsVertex(self, v: Iterable[TypeVar("V")]) -> bool:
        pass

    def getConnectedVertices(self, v: Iterable[TypeVar("V")]) -> Iterable[V]:
        pass

    def getDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    def getEdge(
        self, source: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> Any:
        pass

    def getEdges(self) -> Iterable[TypeVar("E")]:
        pass

    def getOrder(self) -> int:
        pass

    def getSize(self) -> int:
        pass

    def getVertices0(self) -> Iterable[TypeVar("V")]:
        pass

    def getVertices1(self, e: Any) -> tuple[V, V]:
        pass

    # Class Methods End
