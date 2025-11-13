from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import Set, TypeVar
from typing import TypeVar, Set
from typing import TypeVar, Iterable
from typing import Any
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import Iterator, TypeVar

# Imports End


class SuperVertex:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __vertices: Set[TypeVar("V")] = None
    __orderedEdges: Set[TypeVar("WE")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        source: Iterable[TypeVar("V")],
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightComparator: "WeightedEdgesComparator",
    ) -> None:
        pass

    def getMinimumWeightEdge(self) -> Any:
        pass

    def iterator(self) -> Iterator[TypeVar("V")]:
        pass

    def merge(self, other: Generic[TypeVar("V"), TypeVar("W"), TypeVar("WE")]) -> None:
        pass

    # Class Methods End
