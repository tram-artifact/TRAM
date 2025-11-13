from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Callable
from collections import deque
from typing import List, TypeVar
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import TypeVar, Iterable

# Imports End


class DefaultSpanningTreeSourceSelector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __weightedEdges: Generic[WE, W] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
    ) -> None:
        pass

    def applyingReverseDeleteAlgorithm(
        self, weightOperations: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def fromArbitrarySource(self) -> Generic[TypeVar("V"), TypeVar("W"), TypeVar("WE")]:
        pass

    def fromSource(
        self, source: object
    ) -> Generic[TypeVar("V"), TypeVar("W"), TypeVar("WE")]:
        pass

    # Class Methods End
