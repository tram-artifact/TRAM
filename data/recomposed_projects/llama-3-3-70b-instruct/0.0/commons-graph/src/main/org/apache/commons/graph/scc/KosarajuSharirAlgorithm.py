from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Iterable
from typing import TypeVar, Set
from typing import List, TypeVar
from typing import Set, TypeVar
from collections import OrderedDict
from collections import deque

# Imports End


class KosarajuSharirAlgorithm:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def __getExpandedVertexList(
        self, source: Iterable[TypeVar("V")], visitedVertices: Set[TypeVar("V")]
    ) -> List[TypeVar("V")]:
        pass

    def perform(self) -> Set[Set[TypeVar("V")]]:
        pass

    def perform0(self) -> Set[Set[TypeVar("V")]]:
        pass

    def perform1(self, source: Iterable[TypeVar("V")]) -> Set[TypeVar("V")]:
        pass

    def __searchRecursive(
        self,
        g: Generic[TypeVar("V"), TypeVar("E")],
        source: Iterable[TypeVar("V")],
        coll: list,
        visited: Set[TypeVar("V")],
        forward: bool,
    ) -> None:
        pass

    # Class Methods End
