from __future__ import annotations

# Imports Begin
from decimal import Decimal, getcontext
from typing import Callable

# Imports End


class BigIntegerWeightBaseOperations:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def append(self, s1: Decimal, s2: Decimal) -> Decimal:
        pass

    def compare(self, o1: int, o2: int) -> Callable[[int, int], int]:
        pass

    def identity(self) -> Decimal:
        pass

    def inverse(self, element: int) -> int:
        pass

    # Class Methods End
