from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Set, TypeVar
from typing import TypeVar, Generic, Set

# Imports End


class ColorsBuilder(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def withColors(
        self, colors: Set[TypeVar("C")]
    ) -> Generic[TypeVar("V"), TypeVar("E"), TypeVar("C")]:
        pass

    # Class Methods End
