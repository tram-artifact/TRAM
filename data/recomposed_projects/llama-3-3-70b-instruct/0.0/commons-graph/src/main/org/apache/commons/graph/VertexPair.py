from __future__ import annotations

# Imports Begin
from typing import TypeVar, Iterable
from typing import Any
from typing import TypeVar, Generic

V = TypeVar("V")
# Imports End


class VertexPair:

    # Class Fields Begin
    __serialVersionUID: int = None
    __head: Iterable[TypeVar("V")] = None
    __tail: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, head: Iterable[TypeVar("V")], tail: Iterable[TypeVar("V")]
    ) -> None:
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def getHead(self) -> Iterable[TypeVar("V")]:
        pass

    def getTail(self) -> Iterable[TypeVar("V")]:
        pass

    def hashCode(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
