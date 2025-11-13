from __future__ import annotations

# Imports Begin
from typing import TypeVar, Iterable
from collections import deque
from typing import TypeVar, Dict

V = TypeVar("V")
from typing import Dict, TypeVar
from typing import TypeVar, Dict, Generic

E = TypeVar("E")
V = TypeVar("V")
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import Any
from typing import Iterable, TypeVar
from typing import List, TypeVar
from typing import Union
from typing import Iterable, TypeVar

V = TypeVar("V")
# Imports End


class InMemoryPath:

    # Class Fields Begin
    __serialVersionUID: int = None
    __source: Iterable[TypeVar("V")] = None
    __target: Iterable[TypeVar("V")] = None
    __vertices: deque = None
    __edges: deque = None
    __successors: Dict[V, V] = None
    __indexedEdges: Dict["VertexPair[V]", "E"] = None
    __indexedVertices: Dict[E, "VertexPair[V]"] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, start: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def __addConnection(
        self, head: Iterable[TypeVar("V")], edge: Any, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def addConnectionInHead(
        self, head: Iterable[TypeVar("V")], edge: Any, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def addConnectionInTail(
        self, head: Iterable[TypeVar("V")], edge: Any, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def containsEdge(self, e: Any) -> bool:
        pass

    def containsVertex(self, v: Iterable[TypeVar("V")]) -> bool:
        pass

    def equals(self, obj: Any) -> bool:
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

    def getOrder(self) -> int:
        pass

    def getSize(self) -> int:
        pass

    def getSource(self) -> Iterable[TypeVar("V")]:
        pass

    def getTarget(self) -> Iterable[TypeVar("V")]:
        pass

    def getVertices0(self) -> Iterable[V]:
        pass

    def getVertices1(self, e: Any) -> tuple[V, V]:
        pass

    def hashCode(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
