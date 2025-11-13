from __future__ import annotations

# Imports Begin
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Collection, Any
from typing import Any

# Imports End


class BaseGraphVisitHandler:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def discoverEdge(
        self, head: Iterable[TypeVar("V")], edge: Any, tail: Iterable[TypeVar("V")]
    ) -> "VisitState":
        pass

    def discoverGraph(self, graph: Generic) -> None:
        pass

    def discoverVertex(self, vertex: Iterable[TypeVar("V")]) -> "VisitState":
        pass

    def finishEdge(
        self, head: Iterable[TypeVar("V")], edge: Any, tail: Iterable[TypeVar("V")]
    ) -> "VisitState":
        pass

    def finishGraph(self, graph: Generic) -> None:
        pass

    def finishVertex(self, vertex: Iterable[TypeVar("V")]) -> "VisitState":
        pass

    def onCompleted(self) -> Any:
        pass

    # Class Methods End
