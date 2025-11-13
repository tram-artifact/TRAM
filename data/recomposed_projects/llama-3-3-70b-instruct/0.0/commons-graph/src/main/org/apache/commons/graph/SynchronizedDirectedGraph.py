from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Iterable
from typing import Iterable, TypeVar
from typing import Iterable, TypeVar

V = TypeVar("V")
# Imports End


class SynchronizedDirectedGraph:

    # Class Fields Begin
    __serialVersionUID: int = None
    __directedGraph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, g: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def getInbound(self, v: Iterable[TypeVar("V")]) -> Iterable[TypeVar("V")]:
        pass

    def getInDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    def getOutbound(self, v: Iterable[TypeVar("V")]) -> Iterable[V]:
        pass

    def getOutDegree(self, v: Iterable[TypeVar("V")]) -> int:
        pass

    # Class Methods End
