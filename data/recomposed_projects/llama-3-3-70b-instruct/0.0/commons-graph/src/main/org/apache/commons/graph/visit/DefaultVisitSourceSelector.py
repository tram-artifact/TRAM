from __future__ import annotations

# Imports Begin
from typing import TypeVar
from typing import TypeVar, Generic

# Imports End


class DefaultVisitSourceSelector:

    # Class Fields Begin
    __graph: object = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic) -> None:
        pass

    def from_(
        self, source: object
    ) -> Generic[TypeVar("V"), TypeVar("E"), TypeVar("G")]:
        pass

    # Class Methods End
