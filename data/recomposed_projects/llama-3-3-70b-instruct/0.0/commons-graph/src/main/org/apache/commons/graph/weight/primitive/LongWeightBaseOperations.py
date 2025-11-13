from __future__ import annotations

# Imports Begin
from typing import Optional
from typing import Callable

# Imports End


class LongWeightBaseOperations:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def append(self, s1: int, s2: int) -> int:
        pass

    def compare(self, s1: int, s2: int) -> Callable[[int, int], int]:
        pass

    def identity(self) -> int:
        pass

    def inverse(self, element: int) -> int:
        pass

    # Class Methods End
