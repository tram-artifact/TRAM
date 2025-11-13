from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Callable

# Imports End


class GraphVisitHandler(ABC):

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

    def onCompleted(self) -> Callable[[], None]:
        pass

    # Class Methods End
