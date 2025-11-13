from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Iterable

# Imports End


class Path(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getSource(self) -> Iterable[TypeVar("V")]:
        pass

    def getTarget(self) -> Iterable[TypeVar("V")]:
        pass

    # Class Methods End
