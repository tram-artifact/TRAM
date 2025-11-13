from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic

# Imports End


class DefaultGrapher:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def addEdge(self, arc: object) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def addVertex(self, node: object) -> object:
        pass

    # Class Methods End
