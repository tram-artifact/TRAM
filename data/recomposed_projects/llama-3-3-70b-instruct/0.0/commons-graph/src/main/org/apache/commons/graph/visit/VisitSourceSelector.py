from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class VisitSourceSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def from_(
        self, source: object
    ) -> Generic[TypeVar("V"), TypeVar("E"), TypeVar("G")]:
        pass

    # Class Methods End
