from __future__ import annotations

# Imports Begin
from typing import Dict, Set, TypeVar
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Collection, Any
from collections import OrderedDict
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import Iterable, TypeVar

# Imports End


class DirectedMutableGraph:

    # Class Fields Begin
    __serialVersionUID: int = None
    __inbound: Dict[TypeVar("V"), Set[TypeVar("V")]] = None
    __outbound: Dict[TypeVar("V"), Set[TypeVar("V")]] = None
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

    def getInbound(self, v: Iterable[TypeVar("V")]) -> Iterable[TypeVar("V")]:
        pass

    def getInDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    def getOutbound(self, v: Iterable[TypeVar("V")]) -> Iterable[TypeVar("V")]:
        pass

    def getOutDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    # Class Methods End
