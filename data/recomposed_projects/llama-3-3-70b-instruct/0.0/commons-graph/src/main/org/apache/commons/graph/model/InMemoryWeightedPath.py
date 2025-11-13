from __future__ import annotations

# Imports Begin
from typing import TypeVar, Protocol
from typing import TypeVar, Generic
from typing import Any
from typing import TypeVar, Iterable
from typing import TypeVar, Callable, Generic
from typing import Union

# Imports End


class InMemoryWeightedPath:

    # Class Fields Begin
    __serialVersionUID: int = None
    __weightOperations: "Monoid" = None
    __weightedEdges: Generic[TypeVar("WE"), TypeVar("W")] = None
    __weight: Any = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        start: Iterable[TypeVar("V")],
        target: Iterable[TypeVar("V")],
        weightOperations: "Monoid",
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
    ) -> None:
        pass

    def addConnectionInHead(
        self, head: Iterable[TypeVar("V")], edge: object, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def addConnectionInTail(
        self, head: Iterable[TypeVar("V")], edge: object, tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def getWeight(self) -> Any:
        pass

    def hashCode(self) -> int:
        pass

    def __increaseWeight(self, edge: object) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
