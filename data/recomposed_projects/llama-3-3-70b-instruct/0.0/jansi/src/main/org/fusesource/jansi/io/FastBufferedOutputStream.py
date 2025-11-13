from __future__ import annotations

# Imports Begin
import io
import numpy as np
import array

# Imports End


class FastBufferedOutputStream:

    # Class Fields Begin
    _buf: bytes = None
    _count: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, out: io.BytesIO) -> None:
        pass

    def write0(self, b: int) -> None:
        pass

    def write1(self, b: bytes, off: int, len_: int) -> None:
        pass

    def __flushBuffer(self) -> None:
        pass

    def flush(self) -> None:
        pass

    # Class Methods End
