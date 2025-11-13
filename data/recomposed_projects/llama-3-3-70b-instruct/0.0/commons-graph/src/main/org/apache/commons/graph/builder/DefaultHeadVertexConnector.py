from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Collection, Any

# Imports End


class DefaultHeadVertexConnector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    __edge: Any = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")], edge: Any) -> None:
        pass

    def from_(self, head: object) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    # Class Methods End
