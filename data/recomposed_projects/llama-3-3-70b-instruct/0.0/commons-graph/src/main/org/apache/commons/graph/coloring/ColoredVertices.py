from __future__ import annotations

# Imports Begin
from typing import TypeVar, Dict

V = TypeVar("V")
C = TypeVar("C")
from typing import List, TypeVar
from typing import TypeVar, Iterable
from typing import Any

# Imports End


class ColoredVertices:

    # Class Fields Begin
    __coloredVertices: Dict[V, C] = None
    __usedColor: List[TypeVar("C")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def addColor(self, v: Iterable[TypeVar("V")], color: Any) -> None:
        pass

    def containsColoredVertex(self, vertex: Iterable[TypeVar("V")]) -> bool:
        pass

    def getColor(self, v: Iterable[TypeVar("V")]) -> Any:
        pass

    def getRequiredColors(self) -> int:
        pass

    def removeColor(self, v: Iterable[TypeVar("V")]) -> None:
        pass

    # Class Methods End
