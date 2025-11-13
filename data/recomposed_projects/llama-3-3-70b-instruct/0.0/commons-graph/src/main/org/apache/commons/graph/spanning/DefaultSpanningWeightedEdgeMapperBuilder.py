from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import Callable, TypeVar

# Imports End


class DefaultSpanningWeightedEdgeMapperBuilder:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("WE")]) -> None:
        pass

    def whereEdgesHaveWeights(
        self, weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")]
    ) -> Generic[TypeVar("V"), TypeVar("W"), TypeVar("WE")]:
        pass

    # Class Methods End
