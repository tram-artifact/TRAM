from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Any

# Imports End


class TailVertexConnector(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def to(self, tail: Any) -> None:
        pass

    # Class Methods End
