from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Callable, Generic
from typing import TypeVar, Generic

# Imports End


class SpanningWeightedEdgeMapperBuilder(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def whereEdgesHaveWeights(
        self, weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")]
    ) -> Generic[TypeVar("V"), TypeVar("W"), TypeVar("WE")]:
        pass

    # Class Methods End
