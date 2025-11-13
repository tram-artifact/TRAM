from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic

# Imports End


class DefaultExportSelector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    __name: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def usingDotNotation(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def withName(self, name: str) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    # Class Methods End
