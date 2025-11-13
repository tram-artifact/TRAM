from __future__ import annotations

# Imports Begin
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Collection, Any

# Imports End


class VisitGraphBuilder:

    # Class Fields Begin
    __visitGraph: "BaseMutableGraph" = None
    # Class Fields End

    # Class Methods Begin
    def discoverEdge(
        self, head: Iterable[TypeVar("V")], edge: Any, tail: Iterable[TypeVar("V")]
    ) -> "VisitState":
        pass

    def discoverGraph(self, graph: Generic) -> None:
        pass

    def onCompleted(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    # Class Methods End
