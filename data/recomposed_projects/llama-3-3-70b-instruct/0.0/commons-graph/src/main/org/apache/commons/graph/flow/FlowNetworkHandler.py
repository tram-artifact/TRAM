from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Iterable
from typing import TypeVar, Generic

W = TypeVar("W")
from typing import TypeVar, Dict

E = TypeVar("E")
W = TypeVar("W")
from typing import TypeVar, Generic

V = TypeVar("V")
E = TypeVar("E")
W = TypeVar("W")
from typing import TypeVar, Callable
from typing import TypeVar, Generic, Collection, Any
from typing import Any

# Imports End


class FlowNetworkHandler:

    # Class Fields Begin
    __flowNetwork: Generic[TypeVar("V"), TypeVar("E")] = None
    __source: Iterable[TypeVar("V")] = None
    __target: Iterable[TypeVar("V")] = None
    __weightOperations: Generic[W] = None
    __weightedEdges: Generic[TypeVar("E"), TypeVar("W")] = None
    __maxFlow: object = None
    __residualEdgeCapacities: Dict[E, W] = None
    __predecessors: list = None
    __foundAugmentingPath: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        flowNetwork: Generic[TypeVar("V"), TypeVar("E")],
        source: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
        weightOperations: Generic[TypeVar("W")],
        weightedEdges: Callable[[TypeVar("E")], TypeVar("W")],
    ) -> None:
        pass

    def discoverEdge(
        self, head: Iterable[TypeVar("V")], edge: Any, tail: Iterable[TypeVar("V")]
    ) -> "VisitState":
        pass

    def discoverGraph(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def discoverVertex(self, vertex: Iterable[TypeVar("V")]) -> "VisitState":
        pass

    def finishVertex(self, vertex: Iterable[TypeVar("V")]) -> "VisitState":
        pass

    def hasAugmentingPath(self) -> bool:
        pass

    def onCompleted(self) -> Any:
        pass

    def updateResidualNetworkWithCurrentAugmentingPath(self) -> None:
        pass

    # Class Methods End
