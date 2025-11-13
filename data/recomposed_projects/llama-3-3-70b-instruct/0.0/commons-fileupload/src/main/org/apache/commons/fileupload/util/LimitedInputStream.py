from __future__ import annotations

# Imports Begin
from abc import ABC
from io import BytesIO

# Imports End


class LimitedInputStream(ABC):

    # Class Fields Begin
    __sizeMax: int = None
    __count: int = None
    __closed: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, inputStream: BytesIO, pSizeMax: int) -> None:
        pass

    def _raiseError(self, pSizeMax: int, pCount: int) -> None:
        pass

    def __checkLimit(self) -> None:
        pass

    def read0(self) -> int:
        pass

    def read1(self, b: bytes, off: int, len_: int) -> int:
        pass

    def isClosed(self) -> bool:
        pass

    def close(self) -> None:
        pass

    # Class Methods End
