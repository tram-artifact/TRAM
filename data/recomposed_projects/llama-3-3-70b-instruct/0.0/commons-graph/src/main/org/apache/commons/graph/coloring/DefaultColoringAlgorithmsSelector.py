from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import Set, TypeVar
from typing import TypeVar, Generic, Set
from typing import List, TypeVar
from typing import TypeVar, Iterable
from typing import Iterator, TypeVar
from typing import Any
from typing import TypeVar, List

# Imports End


class DefaultColoringAlgorithmsSelector:

    # Class Fields Begin
    __g: Generic[TypeVar("V"), TypeVar("E")] = None
    __colors: Set[TypeVar("C")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, g: Generic[TypeVar("V"), TypeVar("E")], colors: Set[TypeVar("C")]
    ) -> None:
        pass

    def applyingBackTrackingAlgorithm0(self) -> Generic[TypeVar("V"), TypeVar("C")]:
        pass

    def applyingBackTrackingAlgorithm1(
        self, partialColoredVertex: Generic[TypeVar("V"), TypeVar("C")]
    ) -> Generic[TypeVar("V"), TypeVar("C")]:
        pass

    def applyingGreedyAlgorithm(self) -> Generic[TypeVar("V"), TypeVar("C")]:
        pass

    def __backtraking(
        self,
        currentVertexIndex: int,
        verticesList: List[TypeVar("V")],
        coloredVertices: Generic[TypeVar("V"), TypeVar("C")],
    ) -> bool:
        pass

    def __isThereColorConflict(
        self,
        currentVertex: Iterable[TypeVar("V")],
        coloredVertices: dict[TypeVar("V"), TypeVar("C")],
    ) -> bool:
        pass

    # Class Methods End
