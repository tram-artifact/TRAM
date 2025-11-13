from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class AbstractGraphConnection(ABC):

    # Class Fields Begin
    __connector: Generic[TypeVar("V"), TypeVar("E")] = None
    # Class Fields End

    # Class Methods Begin
    def _addEdge(self, arc: object) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def _addVertex(self, node: object) -> object:
        pass

    def connect0(self) -> None:
        pass

    def connect(self, connector: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    def connect1(self, connector: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    # Class Methods End
