from __future__ import annotations

# Imports Begin
from typing import Dict, Set, TypeVar
from typing import TypeVar, Iterable
from typing import Optional
from typing import Set, TypeVar
from typing import TypeVar, Set
from typing import Callable
from typing import Iterator, TypeVar
from collections import deque

# Imports End


class UncoloredOrderedVertices:

    # Class Fields Begin
    __orderedVertices: Dict[int, Set[TypeVar("V")]] = None
    # Class Fields End

    # Class Methods Begin
    def addVertexDegree(self, v: Iterable[TypeVar("V")], degree: int) -> None:
        pass

    def compare(self, o1: int, o2: int) -> int:
        pass

    def iterator(self) -> Iterator[TypeVar("V")]:
        pass

    def size(self) -> int:
        pass

    # Class Methods End
