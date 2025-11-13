from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Callable

# Imports End


class GraphConnection(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def connect(self, grapher: Generic[TypeVar("V"), TypeVar("E")]) -> None:
        pass

    # Class Methods End
