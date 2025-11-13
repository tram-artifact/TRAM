from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic
from typing import Any

# Imports End


class VisitAlgorithmsSelector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def applyingBreadthFirstSearch0(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def applyingBreadthFirstSearch1(
        self, handler: Generic[TypeVar("V"), TypeVar("E"), TypeVar("G"), TypeVar("O")]
    ) -> Any:
        pass

    def applyingDepthFirstSearch0(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def applyingDepthFirstSearch1(
        self, handler: Generic[TypeVar("V"), TypeVar("E"), TypeVar("G"), TypeVar("O")]
    ) -> Any:
        pass

    # Class Methods End
