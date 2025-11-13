from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class GraphConnector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def addEdge(self, arc: object) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    def addVertex(self, node: object) -> object:
        pass

    # Class Methods End
