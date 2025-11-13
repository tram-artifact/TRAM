from __future__ import annotations

# Imports Begin
import numpy as np

# Imports End


class LongDelta:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def delta0(data: list[int]) -> None:
        pass

    @staticmethod
    def delta1(data: list[int], start: int, length: int, init: int) -> int:
        pass

    @staticmethod
    def delta2(
        data: list[int], start: int, length: int, init: int, out: list[int]
    ) -> int:
        pass

    @staticmethod
    def inverseDelta(data: list[int]) -> None:
        pass

    @staticmethod
    def fastinverseDelta0(data: list[int]) -> None:
        pass

    @staticmethod
    def fastinverseDelta1(data: np.ndarray, start: int, length: int, init: int) -> int:
        pass

    # Class Methods End
