from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic, Collection, Any
from typing import Optional

# Imports End


class DisjointSetNode:

    # Class Fields Begin
    __element: Any = None
    __parent: "DisjointSetNode" = None
    __rank: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, element: Any) -> None:
        pass

    def compareTo(self, o: "DisjointSetNode") -> int:
        pass

    def getElement(self) -> Any:
        pass

    def getParent(self) -> "DisjointSetNode":
        pass

    def getRank(self) -> int:
        pass

    def increaseRank(self) -> None:
        pass

    def setParent(self, parent: "DisjointSetNode") -> None:
        pass

    def setRank(self, rank: int) -> None:
        pass

    # Class Methods End
