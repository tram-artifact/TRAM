from __future__ import annotations

# Imports Begin
from typing import List, TypeVar
from typing import TypeVar, Iterable

# Imports End


class ConnectedComponentHandler:

    # Class Fields Begin
    __touchedVertices: List[TypeVar("V")] = None
    __untouchedVertices: List[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, untouchedVertices: List[TypeVar("V")]) -> None:
        pass

    def finishVertex(self, vertex: Iterable[TypeVar("V")]) -> "VisitState":
        pass

    def onCompleted(self) -> List[TypeVar("V")]:
        pass

    # Class Methods End
