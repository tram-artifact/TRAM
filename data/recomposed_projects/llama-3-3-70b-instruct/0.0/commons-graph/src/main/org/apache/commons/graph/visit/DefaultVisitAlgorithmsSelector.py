from __future__ import annotations

# Imports Begin
from typing import TypeVar
from typing import TypeVar, Iterable
from typing import TypeVar, Generic
from typing import TypeVar, Callable, Generic
from typing import Any
from collections import deque
from typing import TypeVar, Generic

V = TypeVar("V")
from typing import Set, TypeVar
from typing import TypeVar, Set
from typing import TypeVar, Generic, Collection, Any
from typing import Iterator, TypeVar

# Imports End


class DefaultVisitAlgorithmsSelector:

    # Class Fields Begin
    __graph: object = None
    __source: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic, source: Iterable[TypeVar("V")]) -> None:
        pass

    def applyingBreadthFirstSearch0(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def applyingBreadthFirstSearch1(
        self,
        handler: Callable[[TypeVar("V"), TypeVar("E"), TypeVar("G")], TypeVar("O")],
    ) -> Any:
        pass

    def applyingDepthFirstSearch0(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def applyingDepthFirstSearch1(
        self, handler: Generic[TypeVar("V"), TypeVar("E"), TypeVar("G"), TypeVar("O")]
    ) -> Any:
        pass

    def __applyingSearch(
        self,
        handler: Generic[TypeVar("V"), TypeVar("E"), TypeVar("G"), TypeVar("O")],
        enqueue: bool,
    ) -> Any:
        pass

    # Class Methods End
