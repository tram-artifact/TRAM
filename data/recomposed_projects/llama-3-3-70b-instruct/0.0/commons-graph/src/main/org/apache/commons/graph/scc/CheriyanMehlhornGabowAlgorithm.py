from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import Set, TypeVar
from typing import TypeVar, Dict
from typing import Dict, TypeVar

V = TypeVar("V")
from collections import deque
from typing import TypeVar, Iterable
from typing import List, Set, TypeVar
from typing import TypeVar, Set

# Imports End


class CheriyanMehlhornGabowAlgorithm:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    __marked: Set[TypeVar("V")] = None
    __preorder: Dict[TypeVar("V"), int] = None
    __sscId: Dict[V, int] = None
    __s: deque = None
    __p: deque = None
    __preorderCounter: int = None
    __sscCounter: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def __dfs(self, vertex: Iterable[TypeVar("V")]) -> None:
        pass

    def perform(self) -> Set[Set[TypeVar("V")]]:
        pass

    # Class Methods End
