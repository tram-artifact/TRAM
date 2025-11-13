from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic, Collection, Any

# Imports End


class FibonacciHeapNode:

    # Class Fields Begin
    __element: Any = None
    __parent: "FibonacciHeapNode" = None
    __left: "FibonacciHeapNode" = None
    __right: "FibonacciHeapNode" = None
    __child: "FibonacciHeapNode" = None
    __degree: int = None
    __marked: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, element: Any) -> None:
        pass

    def decraeseDegree(self) -> None:
        pass

    def getChild(self) -> "FibonacciHeapNode":
        pass

    def getDegree(self) -> int:
        pass

    def getElement(self) -> Any:
        pass

    def getLeft(self) -> "FibonacciHeapNode":
        pass

    def getParent(self) -> "FibonacciHeapNode":
        pass

    def getRight(self) -> "FibonacciHeapNode":
        pass

    def incraeseDegree(self) -> None:
        pass

    def isMarked(self) -> bool:
        pass

    def setChild(self, child: "FibonacciHeapNode") -> None:
        pass

    def setLeft(self, left: "FibonacciHeapNode") -> None:
        pass

    def setMarked(self, marked: bool) -> None:
        pass

    def setParent(self, parent: "FibonacciHeapNode") -> None:
        pass

    def setRight(self, right: "FibonacciHeapNode") -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
