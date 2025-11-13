from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class SpanningTreeSourceSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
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
