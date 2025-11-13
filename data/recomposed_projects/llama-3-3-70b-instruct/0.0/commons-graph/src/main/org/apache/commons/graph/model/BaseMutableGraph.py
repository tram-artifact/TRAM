from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Collection, Any
from collections import OrderedDict
from typing import TypeVar, Generic

V = TypeVar("V")
# Imports End


class BaseMutableGraph(ABC):

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def addEdge(
        self, head: Iterable[TypeVar("V")], e: Any, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def addVertex(self, v: Iterable[TypeVar("V")]) -> None:
        pass

    def _decorateAddEdge(
        self, head: Iterable[TypeVar("V")], e: Any, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def _decorateAddVertex(self, v: Iterable[TypeVar("V")]) -> None:
        pass

    def _decorateRemoveEdge(self, e: Any) -> None:
        pass

    def _decorateRemoveVertex(self, v: Iterable[TypeVar("V")]) -> None:
        pass

    def _internalAddEdge(
        self, head: Iterable[TypeVar("V")], e: Any, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def _internalRemoveEdge(
        self, head: Iterable[TypeVar("V")], e: Any, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def removeEdge(self, e: Any) -> None:
        pass

    def removeVertex(self, v: Iterable[TypeVar("V")]) -> None:
        pass

    # Class Methods End
