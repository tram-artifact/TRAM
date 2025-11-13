from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class ShortestPathAlgorithmSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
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
