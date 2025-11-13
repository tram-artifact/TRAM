from __future__ import annotations

# Imports Begin
import random
import numpy as np
from typing import List
from typing import Iterator
import typing

# Imports End


class UniformDataGenerator:

    # Class Fields Begin
    rand: random.Random = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, seed: int) -> None:
        pass

    def generateUniformHash(self, N: int, Max: int) -> List[int]:
        pass

    @staticmethod
    def negate(x: list[int], Max: int) -> list[int]:
        pass

    def generateUniform(self, N: int, Max: int) -> list[int]:
        pass

    def generateUniformBitmap(self, N: int, Max: int) -> np.ndarray:
        pass

    # Class Methods End
