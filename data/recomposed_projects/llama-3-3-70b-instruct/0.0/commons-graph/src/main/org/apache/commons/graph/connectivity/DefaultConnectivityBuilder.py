from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic

# Imports End


class DefaultConnectivityBuilder:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def includingAllVertices(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def includingVertices(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    # Class Methods End
