from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import Set, TypeVar

# Imports End


class DefaultColorsBuilder:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def withColors(
        self, colors: Set[TypeVar("C")]
    ) -> Generic[TypeVar("V"), TypeVar("E"), TypeVar("C")]:
        pass

    # Class Methods End
