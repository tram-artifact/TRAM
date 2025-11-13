from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Dict, Set, TypeVar
from typing import Set, TypeVar
from typing import Dict, TypeVar
from typing import TypeVar, Dict, Generic

E = TypeVar("E")
V = TypeVar("V")
from typing import Optional, Any
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Iterable
from typing import Any
from typing import Iterable, TypeVar

V = TypeVar("V")
from typing import TypeVar, Generic

V = TypeVar("V")
# Imports End


class BaseGraph(ABC):

    # Class Fields Begin
    __serialVersionUID: int = None
    __adjacencyList: Dict[TypeVar("V"), Set[TypeVar("V")]] = None
    __allEdges: Set[TypeVar("E")] = None
    __indexedEdges: Dict["VertexPair[V]", "E"] = None
    __indexedVertices: Dict[E, "VertexPair[V]"] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def _checkGraphCondition(expression: bool, errorMessageTemplate: str) -> None:
        pass

    def containsEdge(self, e: Any) -> bool:
        pass

    def containsVertex(self, v: Iterable[TypeVar("V")]) -> bool:
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def _getAdjacencyList(self) -> Dict[TypeVar("V"), Set[TypeVar("V")]]:
        pass

    def _getAllEdges(self) -> Set[TypeVar("E")]:
        pass

    def getConnectedVertices(self, v: Iterable[TypeVar("V")]) -> Iterable[V]:
        pass

    def getEdge(
        self, source: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> Any:
        pass

    def getEdges(self) -> Iterable[TypeVar("E")]:
        pass

    def _getIndexedEdges(self) -> Dict["VertexPair[V]", "E"]:
        pass

    def _getIndexedVertices(self) -> Dict[TypeVar("E"), TypeVar("V")]:
        pass

    def getOrder(self) -> int:
        pass

    def getSize(self) -> int:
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
