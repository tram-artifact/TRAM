from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Iterable
from typing import TypeVar, Generic

W = TypeVar("W")
from typing import TypeVar, Callable
from typing import Set, TypeVar
from typing import TypeVar, Set
from collections import deque
from heapq import heapify, heappop, heappush
from typing import TypeVar, Generic, Dict

V = TypeVar("V")
WE = TypeVar("WE")
W = TypeVar("W")
from typing import Iterable, TypeVar

V = TypeVar("V")
# Imports End


class DefaultHeuristicBuilder:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __weightedEdges: Generic[WE, W] = None
    __start: Iterable[TypeVar("V")] = None
    __goal: Iterable[TypeVar("V")] = None
    __weightOperations: Generic[W] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
        source: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
        weightOperations: Generic[W],
    ) -> None:
        pass

    def withHeuristic(
        self, heuristic: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
