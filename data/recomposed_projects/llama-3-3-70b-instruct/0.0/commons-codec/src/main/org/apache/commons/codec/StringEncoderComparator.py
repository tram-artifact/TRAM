from __future__ import annotations

# Imports Begin
from typing import Any
from typing import TypeVar
from typing import TypeVar, Protocol

# Imports End


class StringEncoderComparator:

    # Class Fields Begin
    __stringEncoder: "StringEncoder" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, stringEncoder: "StringEncoder") -> None:
        pass

    def compare(self, o1: Any, o2: Any) -> int:
        pass

    # Class Methods End
