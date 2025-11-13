from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Set, TypeVar
from typing import TypeVar, Set
from typing import TypeVar, Set

V = TypeVar("V")
# Imports End


class SccAlgorithmSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def applyingCheriyanMehlhornGabow(self) -> Set[Set[TypeVar("V")]]:
        pass

    def applyingKosarajuSharir0(self) -> Set[Set[TypeVar("V")]]:
        pass

    def applyingKosarajuSharir1(self, source: Set[TypeVar("V")]) -> Set[V]:
        pass

    def applyingTarjan(self) -> Set[Set[TypeVar("V")]]:
        pass

    # Class Methods End
