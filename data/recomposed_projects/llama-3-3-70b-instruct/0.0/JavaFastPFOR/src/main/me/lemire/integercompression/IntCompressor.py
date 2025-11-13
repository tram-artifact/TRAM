from __future__ import annotations

# Imports Begin
import numpy as np
from typing import List

# Imports End


class IntCompressor:

    # Class Fields Begin
    codec: "SkippableIntegerCODEC" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, c: "SkippableIntegerCODEC") -> None:
        pass

    def compress(self, input_: np.ndarray) -> np.ndarray:
        pass

    def uncompress(self, compressed: List[int]) -> List[int]:
        pass

    # Class Methods End
