from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Callable, Generic
from typing import Dict, TypeVar
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import TypeVar, Iterable
from typing import TypeVar, Generic, Dict

V = TypeVar("V")
WE = TypeVar("WE")
W = TypeVar("W")
# Imports End


class DefaultPathSourceSelector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __weightedEdges: Generic[WE, W] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
    ) -> None:
        pass

    def applyingFloydWarshall(
        self, weightOperations: object
    ) -> "AllVertexPairsShortestPath":
        pass

    def from_(
        self, source: object
    ) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    def __pathReconstruction(
        self,
        path: list,
        source: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
        next_: Dict["VertexPair[V]", "V"],
    ) -> None:
        pass

    # Class Methods End
