from __future__ import annotations

# Imports Begin
import unittest
import pytest
import random
import numpy as np
import array
import typing
from typing import Iterator
import sys

# Imports End


class LongUniformDataGenerator:

    # Class Fields Begin
    rand: random.Random = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, seed: int) -> None:
        pass

    def generateUniformHash(self, N: int, Max: int) -> list[int]:
        pass

    @staticmethod
    def negate(x: list[int], Max: int) -> list[int]:
        pass

    @staticmethod
    def __saturatedCast(toInt: int) -> int:
        pass

    # Class Methods End
