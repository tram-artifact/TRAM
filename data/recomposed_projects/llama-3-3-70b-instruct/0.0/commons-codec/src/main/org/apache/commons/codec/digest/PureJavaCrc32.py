from __future__ import annotations

# Imports Begin
import numpy as np

# Imports End


class PureJavaCrc32:

    # Class Fields Begin
    __T: np.ndarray = None
    __crc: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def getValue(self) -> int:
        pass

    def reset(self) -> None:
        pass

    def ___reset(self) -> None:
        pass

    def update0(self, b: bytes, offset: int, len_: int) -> None:
        pass

    def update1(self, b: int) -> None:
        pass

    # Class Methods End
