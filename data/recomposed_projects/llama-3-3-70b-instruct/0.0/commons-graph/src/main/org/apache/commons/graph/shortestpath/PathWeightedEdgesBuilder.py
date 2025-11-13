from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Dict
from typing import TypeVar, Generic

# Imports End


class PathWeightedEdgesBuilder(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def whereEdgesHaveWeights(
        self, weightedEdges: Dict[str, str]
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
