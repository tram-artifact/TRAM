from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Collection, Any
from typing import TypeVar, Iterable
from typing import TypeVar, Any

# Imports End


class DefaultTailVertexConnector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    __edge: Any = None
    __head: Iterable[TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        graph: Generic[TypeVar("V"), TypeVar("E")],
        edge: Any,
        head: Iterable[TypeVar("V")],
    ) -> None:
        pass

    def to(self, tail: Any) -> None:
        pass

    # Class Methods End
