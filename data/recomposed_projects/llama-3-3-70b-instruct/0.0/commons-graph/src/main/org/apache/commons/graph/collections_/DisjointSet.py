from __future__ import annotations

# Imports Begin
from typing import TypeVar, Dict, Generic

E = TypeVar("E")
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Collection, Any

# Imports End


class DisjointSet:

    # Class Fields Begin
    __disjointSets: Dict[E, "DisjointSetNode[E]"] = None
    # Class Fields End

    # Class Methods Begin
    def __find0(self, node: "DisjointSetNode") -> "DisjointSetNode":
        pass

    def find1(self, e: Any) -> Any:
        pass

    def __getNode(self, e: Any) -> "DisjointSetNode":
        pass

    def union(self, e1: Any, e2: Any) -> None:
        pass

    # Class Methods End
