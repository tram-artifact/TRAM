from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Protocol

V = TypeVar("V")
from typing import Set, TypeVar
from typing import TypeVar, Generic, Set
from typing import TypeVar, Iterable

# Imports End


class DefaultSccAlgorithmSelector:

    # Class Fields Begin
    __graph: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def __applying(self, algorithm: Protocol) -> Set[Set[TypeVar("V")]]:
        pass

    def applyingCheriyanMehlhornGabow(self) -> Set[Set[TypeVar("V")]]:
        pass

    def applyingKosarajuSharir0(self) -> Set[Set[TypeVar("V")]]:
        pass

    def applyingKosarajuSharir1(
        self, source: Iterable[TypeVar("V")]
    ) -> Set[TypeVar("V")]:
        pass

    def applyingTarjan(self) -> Set[Set[TypeVar("V")]]:
        pass

    # Class Methods End
