from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any
from typing import TypeVar, Generic

# Imports End


class TargetSourceSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def applyingBelmannFord(
        self, weightOperations: object
    ) -> "AllVertexPairsShortestPath":
        pass

    def to(self, target: Any) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
