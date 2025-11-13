from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Collection, Any

# Imports End


class MutableGraph(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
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
