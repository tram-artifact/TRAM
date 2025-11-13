from __future__ import annotations

# Imports Begin
from typing import Any
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar

E = TypeVar("E")
from typing import TypeVar, Iterable
from typing import Iterable, TypeVar
import threading
from typing import TypeAlias
from typing import TypeVar, Generic

V = TypeVar("V")
# Imports End


class SynchronizedGraph:

    # Class Fields Begin
    __serialVersionUID: int = None
    _lock: Any = None
    _g: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, g: Generic[TypeVar("V"), TypeVar("E")]) -> None:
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

    def getVertices0(self) -> Iterable[TypeVar("V")]:
        pass

    def getVertices1(self, e: Any) -> tuple[V, V]:
        pass

    def hashCode(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
