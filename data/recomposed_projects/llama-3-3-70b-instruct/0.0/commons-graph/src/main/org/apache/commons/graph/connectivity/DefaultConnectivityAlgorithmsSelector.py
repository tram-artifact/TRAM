from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import Iterable, TypeVar
from typing import Iterable, TypeVar

V = TypeVar("V")
from typing import TypeVar, List, Collection
from typing import List, TypeVar
from typing import TypeVar, Iterable

# Imports End


class DefaultConnectivityAlgorithmsSelector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    __includedVertices: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, graph: Generic[TypeVar("V"), TypeVar("E")], includedVertices: Iterable[V]
    ) -> None:
        pass

    def applyingMinimumSpanningTreeAlgorithm(self) -> Collection[List[TypeVar("V")]]:
        pass

    # Class Methods End
