from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Iterable
from typing import TypeVar, Callable
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import Any

# Imports End


class DefaultMaxFlowAlgorithmSelector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __weightedEdges: Generic[WE, W] = None
    __source: Iterable[TypeVar("V")] = None
    __target: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
        source: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
    ) -> None:
        pass

    def applyingEdmondsKarp(self, weightOperations: object) -> float:
        pass

    def applyingFordFulkerson(self, weightOperations: object) -> float:
        pass

    def __newFlowNetwok(
        self, graph: Generic[TypeVar("V"), TypeVar("WE")], weightOperations: object
    ) -> "DirectedGraph":
        pass

    # Class Methods End


class EdgeWrapper:

    # Class Fields Begin
    __wrapped: object = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, wrapped: object) -> None:
        pass

    @staticmethod
    def EdgeWrapper1() -> "EdgeWrapper":
        pass

    def getWrapped(self) -> Any:
        pass

    # Class Methods End


class MapperWrapper:

    # Class Fields Begin
    __weightOperations: object = None
    __weightedEdges: Generic[WE, W] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        weightOperations: object,
        weightedEdges: Generic[TypeVar("WE"), TypeVar("W")],
    ) -> None:
        pass

    def map_(self, input_: Generic[TypeVar("WE")]) -> float:
        pass

    # Class Methods End
