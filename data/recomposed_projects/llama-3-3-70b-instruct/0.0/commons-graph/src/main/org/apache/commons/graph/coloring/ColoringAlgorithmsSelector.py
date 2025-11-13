from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class ColoringAlgorithmsSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def applyingBackTrackingAlgorithm0(self) -> Generic[TypeVar("V"), TypeVar("C")]:
        pass

    def applyingBackTrackingAlgorithm1(
        self, partialColoredVertex: Generic[TypeVar("V"), TypeVar("C")]
    ) -> Generic[TypeVar("V"), TypeVar("C")]:
        pass

    def applyingGreedyAlgorithm(self) -> Generic[TypeVar("V"), TypeVar("C")]:
        pass

    # Class Methods End
