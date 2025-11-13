from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Set, TypeVar

# Imports End


class SccAlgorithm(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def perform(self) -> Set[Set[TypeVar("V")]]:
        pass

    # Class Methods End
