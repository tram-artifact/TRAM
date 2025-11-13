from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Iterable, TypeVar
from typing import Iterable, TypeVar

V = TypeVar("V")
from typing import TypeVar, Iterable
from typing import TypeVar, Iterable, Generic

# Imports End


class DirectedGraph(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getInbound(self, v: Iterable[TypeVar("V")]) -> Iterable[V]:
        pass

    def getInDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    def getOutbound(self, v: Iterable[TypeVar("V")]) -> Iterable[V]:
        pass

    def getOutDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    # Class Methods End
