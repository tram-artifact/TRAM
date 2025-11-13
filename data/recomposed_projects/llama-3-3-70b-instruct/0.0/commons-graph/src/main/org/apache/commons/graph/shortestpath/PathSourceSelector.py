from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class PathSourceSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def applyingFloydWarshall(
        self, weightOperations: object
    ) -> "AllVertexPairsShortestPath":
        pass

    def from_(
        self, source: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
