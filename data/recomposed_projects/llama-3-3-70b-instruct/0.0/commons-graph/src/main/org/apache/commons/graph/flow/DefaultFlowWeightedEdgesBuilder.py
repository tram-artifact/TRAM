from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Dict

# Imports End


class DefaultFlowWeightedEdgesBuilder:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("WE")]) -> None:
        pass

    def whereEdgesHaveWeights(
        self, weightedEdges: Dict[str, str]
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
