from __future__ import annotations

# Imports Begin
from typing import BinaryIO
import array
import struct

# Imports End


class BaseNCodecOutputStream:

    # Class Fields Begin
    __doEncode: bool = None
    __baseNCodec: "BaseNCodec" = None
    __singleByte: bytes = None
    __context: "Context" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, output: BinaryIO, basedCodec: "BaseNCodec", doEncode: bool
    ) -> None:
        pass

    def close(self) -> None:
        pass

    def eof(self) -> None:
        pass

    def flush0(self) -> None:
        pass

    def __flush1(self, propagate: bool) -> None:
        pass

    def isStrictDecoding(self) -> bool:
        pass

    def write0(self, array: int, offset: int, len_: int) -> None:
        pass

    def write(self, i: int) -> None:
        pass

    def write1(self, i: int) -> None:
        pass

    # Class Methods End
