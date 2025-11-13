from __future__ import annotations

# Imports Begin
import math
from typing import TypeVar, Set
from typing import TypeVar, Callable, Generic
from typing import TypeVar, Generic
from typing import Callable, TypeVar, Optional
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Callable, Optional
from typing import TypeVar, Protocol
from typing import List, TypeVar
from typing import TypeVar, List
from typing import Any, Collection
from collections import deque
from typing import Iterator, TypeVar
from typing import TypeVar, Iterator, Any
from typing import List, Any
from typing import TypeVar, Any
import io

# Imports End


class FibonacciHeap:

    # Class Fields Begin
    __LOG_PHI: float = None
    __elementsIndex: Set[TypeVar("E")] = None
    __comparator: Callable[[Generic, Generic], int] = None
    __size: int = None
    __trees: int = None
    __markedNodes: int = None
    __minimumNode: "FibonacciHeapNode" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, comparator: Optional[Callable[[object, object], int]]) -> None:
        pass

    @staticmethod
    def FibonacciHeap1() -> "FibonacciHeap":
        pass

    def add(self, e: Any) -> bool:
        pass

    def addAll(self, c: list) -> bool:
        pass

    def __cascadingCut(self, y: "FibonacciHeapNode") -> None:
        pass

    def clear(self) -> None:
        pass

    def __compare(self, o1: "FibonacciHeapNode", o2: "FibonacciHeapNode") -> int:
        pass

    def __consolidate(self) -> None:
        pass

    def contains(self, o: object) -> bool:
        pass

    def containsAll(self, c: Collection[Any]) -> bool:
        pass

    def __cut(self, x: "FibonacciHeapNode", y: "FibonacciHeapNode") -> None:
        pass

    def element(self) -> Any:
        pass

    def isEmpty(self) -> bool:
        pass

    def iterator(self) -> Iterator[TypeVar("E")]:
        pass

    def __link(self, y: "FibonacciHeapNode", x: "FibonacciHeapNode") -> None:
        pass

    def __moveToRoot(self, node: "FibonacciHeapNode") -> None:
        pass

    def offer(self, e: Any) -> bool:
        pass

    def peek(self) -> Any:
        pass

    def poll(self) -> Any:
        pass

    def potential(self) -> int:
        pass

    def remove0(self) -> Any:
        pass

    def remove1(self, o: Any) -> bool:
        pass

    def removeAll(self, c: Collection[Any]) -> bool:
        pass

    def retainAll(self, c: Collection[Any]) -> bool:
        pass

    def size(self) -> int:
        pass

    def toArray0(self) -> List[Any]:
        pass

    def toArray1(self, a: List[TypeVar("T")]) -> List[TypeVar("T")]:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
