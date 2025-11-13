from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Iterable
from typing import TypeVar, Callable
from typing import Set, TypeVar
from typing import Dict, TypeVar
from typing import Dict, TypeVar

V = TypeVar("V")
W = TypeVar("W")
WE = TypeVar("WE")
from typing import List, TypeVar
from collections import deque
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import TypeVar, Set
from heapq import heapify, heappop, heappush

# Imports End


class DefaultSpanningTreeAlgorithmSelector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __weightedEdges: Generic[TypeVar("WE"), TypeVar("W")] = None
    __source: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
        source: Iterable[TypeVar("V")],
    ) -> None:
        pass

    def applyingBoruvkaAlgorithm(
        self, weightOperations: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def applyingKruskalAlgorithm(
        self, weightOperations: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def applyingPrimAlgorithm(
        self, weightOperations: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
