from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Iterable
from typing import TypeVar, Callable
from collections import deque
from heapq import heapify, heappop, heappush
from typing import Set, TypeVar
from typing import TypeVar, Set
from typing import TypeVar, Generic, Dict

V = TypeVar("V")
WE = TypeVar("WE")
W = TypeVar("W")
from typing import Iterable, TypeVar

V = TypeVar("V")
# Imports End


class DefaultShortestPathAlgorithmSelector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __weightedEdges: Generic[WE, W] = None
    __source: Iterable[TypeVar("V")] = None
    __target: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
        source: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
    ) -> None:
        pass

    def applyingAStar(
        self, weightOperations: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def applyingBidirectionalDijkstra(
        self, weightOperations: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def applyingDijkstra(
        self, weightOperations: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
