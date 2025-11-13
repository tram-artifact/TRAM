from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class LinkedConnectionBuilder(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def withConnections(
        self, graphConnection: Generic[TypeVar("V"), TypeVar("E")]
    ) -> Generic:
        pass

    # Class Methods End
