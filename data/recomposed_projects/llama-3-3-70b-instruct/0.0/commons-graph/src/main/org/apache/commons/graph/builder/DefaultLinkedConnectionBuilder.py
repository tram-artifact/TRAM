from __future__ import annotations

# Imports Begin
from typing import TypeVar
from typing import TypeVar, Generic

# Imports End


class DefaultLinkedConnectionBuilder:

    # Class Fields Begin
    __graph: object = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, graph: Generic) -> None:
        pass

    def withConnections(
        self, graphConnection: Generic[TypeVar("V"), TypeVar("E")]
    ) -> Generic:
        pass

    # Class Methods End
