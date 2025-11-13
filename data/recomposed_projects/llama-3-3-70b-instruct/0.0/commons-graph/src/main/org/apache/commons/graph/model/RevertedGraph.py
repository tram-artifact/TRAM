from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Iterable
from typing import Iterable, TypeVar
from typing import Iterable, TypeVar

V = TypeVar("V")
from typing import TypeVar, Generic

V = TypeVar("V")
# Imports End


class RevertedGraph:

    # Class Fields Begin
    __serialVersionUID: int = None
    __directedGraph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, directedGraph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def containsEdge(self, e: Any) -> bool:
        pass

    def containsVertex(self, v: Iterable[TypeVar("V")]) -> bool:
        pass

    def getConnectedVertices(self, v: Iterable[TypeVar("V")]) -> Iterable[TypeVar("V")]:
        pass

    def getDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    def getEdge(
        self, source: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> Any:
        pass

    def getEdges(self) -> Iterable[TypeVar("E")]:
        pass

    def getInbound(self, v: Iterable[TypeVar("V")]) -> Iterable[TypeVar("V")]:
        pass

    def getInDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    def getOrder(self) -> int:
        pass

    def getOutbound(self, v: Iterable[TypeVar("V")]) -> Iterable[TypeVar("V")]:
        pass

    def getOutDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    def getSize(self) -> int:
        pass

    def getVertices0(self) -> Iterable[V]:
        pass

    def getVertices1(self, e: Any) -> tuple[V, V]:
        pass

    # Class Methods End
