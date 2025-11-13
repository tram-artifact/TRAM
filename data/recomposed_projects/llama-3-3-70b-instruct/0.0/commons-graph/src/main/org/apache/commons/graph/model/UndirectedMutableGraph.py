from __future__ import annotations

# Imports Begin
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Collection, Any

# Imports End


class UndirectedMutableGraph:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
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

    def getDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    # Class Methods End
