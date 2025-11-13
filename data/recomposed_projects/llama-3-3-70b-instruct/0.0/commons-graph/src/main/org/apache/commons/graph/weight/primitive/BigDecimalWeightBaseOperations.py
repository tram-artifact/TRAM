from __future__ import annotations

# Imports Begin
from decimal import Decimal

# Imports End


class BigDecimalWeightBaseOperations:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def append(self, s1: Decimal, s2: Decimal) -> Decimal:
        pass

    def compare(self, o1: Decimal, o2: Decimal) -> int:
        pass

    def identity(self) -> Decimal:
        pass

    def inverse(self, element: Decimal) -> Decimal:
        pass

    # Class Methods End
