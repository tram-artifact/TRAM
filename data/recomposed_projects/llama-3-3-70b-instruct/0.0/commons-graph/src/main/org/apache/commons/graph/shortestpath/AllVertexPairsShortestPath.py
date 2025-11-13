from __future__ import annotations

# Imports Begin
from typing import Dict, TypeVar
from typing import TypeVar, Dict, Generic
from typing import TypeVar, Generic

W = TypeVar("W")
from typing import TypeVar, Iterable
from typing import TypeVar, Generic

V = TypeVar("V")
# Imports End


class AllVertexPairsShortestPath:

    # Class Fields Begin
    __paths: Dict["VertexPair[V]", "WeightedPath[V, WE, W]"] = None
    __shortestDistances: Dict["VertexPair[V]", "W"] = None
    __weightOperations: Generic[W] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, weightOperations: Generic[W]) -> None:
        pass

    def addShortestDistance(
        self,
        source: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
        distance: float,
    ) -> None:
        pass

    def addShortestPath(
        self,
        source: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
        weightedPath: Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")],
    ) -> None:
        pass

    def findShortestPath(
        self, source: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def getShortestDistance(
        self, source: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> float:
        pass

    def hasShortestDistance(
        self, source: Iterable[TypeVar("V")], target: Iterable[TypeVar("V")]
    ) -> bool:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
