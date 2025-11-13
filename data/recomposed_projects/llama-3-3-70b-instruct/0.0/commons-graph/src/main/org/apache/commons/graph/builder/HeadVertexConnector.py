from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic

# Imports End


class HeadVertexConnector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def from_(self, head: object) -> Generic[TypeVar("V"), TypeVar("E")]:
        pass

    # Class Methods End
