from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class ExportSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def usingDotNotation(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    # Class Methods End
