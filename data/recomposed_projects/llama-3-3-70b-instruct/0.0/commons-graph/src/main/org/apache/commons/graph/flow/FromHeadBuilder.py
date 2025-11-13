from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class FromHeadBuilder(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def from_(self, head: object) -> Generic[TypeVar("V"), TypeVar("WE"), TypeVar("W")]:
        pass

    # Class Methods End
