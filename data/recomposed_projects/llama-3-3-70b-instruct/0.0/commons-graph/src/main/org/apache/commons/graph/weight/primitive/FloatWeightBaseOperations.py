from __future__ import annotations

# Imports Begin
from typing import Tuple
from typing import Callable
from typing import Union

# Imports End


class FloatWeightBaseOperations:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def append(self, s1: float, s2: float) -> float:
        pass

    def compare(self, s1: float, s2: float) -> Callable[[float, float], int]:
        pass

    def identity(self) -> float:
        pass

    def inverse(self, element: float) -> float:
        pass

    # Class Methods End
