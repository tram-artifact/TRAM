from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Collection, Any
from typing import Any

# Imports End


class SynchronizedMutableGraph:

    # Class Fields Begin
    __serialVersionUID: int = None
    __mutableGraph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, g: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def addEdge(
        self, head: Iterable[TypeVar("V")], e: Any, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def addVertex(self, v: Iterable[TypeVar("V")]) -> None:
        pass

    def removeEdge(self, e: Any) -> None:
        pass

    def removeVertex(self, v: Iterable[TypeVar("V")]) -> None:
        pass

    # Class Methods End
