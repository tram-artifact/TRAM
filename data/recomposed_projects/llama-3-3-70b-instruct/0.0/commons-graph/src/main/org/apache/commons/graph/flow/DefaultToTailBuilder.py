from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic

WE = TypeVar("WE")
W = TypeVar("W")
from typing import TypeVar, Iterable
from typing import TypeVar, Callable, Generic
from typing import TypeVar, Any

# Imports End


class DefaultToTailBuilder:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("WE")] = None
    __weightedEdges: Generic[WE, W] = None
    __head: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("WE")],
        weightedEdges: Callable[[TypeVar("WE")], TypeVar("W")],
        head: Iterable[TypeVar("V")],
    ) -> None:
        pass

    def to(self, tail: Any) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
