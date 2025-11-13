from __future__ import annotations

# Imports Begin
import io
import numpy as np

# Imports End


class QuotedPrintableDecoder:

    # Class Fields Begin
    __UPPER_NIBBLE_SHIFT: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    @staticmethod
    def decode(data: bytes, out: io.BytesIO) -> int:
        pass

    @staticmethod
    def __hexToBinary(b: int) -> int:
        pass

    # Class Methods End
