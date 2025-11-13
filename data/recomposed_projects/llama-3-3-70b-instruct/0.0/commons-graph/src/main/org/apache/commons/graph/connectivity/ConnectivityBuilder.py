from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class ConnectivityBuilder(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def includingAllVertices(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def includingVertices(self) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    # Class Methods End
