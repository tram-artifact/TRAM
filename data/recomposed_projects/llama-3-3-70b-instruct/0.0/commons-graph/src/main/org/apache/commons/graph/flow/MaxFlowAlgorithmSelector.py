from __future__ import annotations

# Imports Begin
from abc import ABC

# Imports End


class MaxFlowAlgorithmSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def applyingEdmondsKarp(self, weightOperations: object) -> float:
        pass

    def applyingFordFulkerson(self, weightOperations: object) -> float:
        pass

    # Class Methods End
