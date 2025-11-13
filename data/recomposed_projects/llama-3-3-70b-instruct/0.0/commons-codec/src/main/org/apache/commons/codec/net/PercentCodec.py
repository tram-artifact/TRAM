from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.BinaryEncoder import BinaryEncoder
from src.main.org.apache.commons.codec.BinaryDecoder import BinaryDecoder
from ctypes import c_uint
import sys
import numpy as np
from typing import Union
from typing import Any

# Imports End


class PercentCodec(BinaryEncoder, BinaryDecoder):

    # Class Fields Begin
    __ESCAPE_CHAR: int = None
    __alwaysEncodeChars: set = None
    __plusForSpace: bool = None
    __alwaysEncodeCharsMin: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, constructorId: int, plusForSpace: bool, alwaysEncodeChars: bytes
    ) -> None:
        pass

    def __insertAlwaysEncodeChars(self, alwaysEncodeCharsArray: bytes) -> None:
        pass

    def __insertAlwaysEncodeChar(self, b: int) -> None:
        pass

    def encode0(self, bytes_: bytes) -> bytes:
        pass

    def __doEncode(
        self, bytes_: bytes, expectedLength: np.int32, willEncode: bool
    ) -> bytes:
        pass

    def __expectedEncodingBytes(self, bytes_: bytes) -> int:
        pass

    def __containsSpace(self, bytes_: bytes) -> bool:
        pass

    def __canEncode(self, c: int) -> bool:
        pass

    def __inAlwaysEncodeCharsRange(self, c: int) -> bool:
        pass

    def __isAsciiChar(self, c: int) -> bool:
        pass

    def decode0(self, bytes_: bytes) -> bytes:
        pass

    def __expectedDecodingBytes(self, bytes_: bytes) -> int:
        pass

    def encode1(self, obj: Any) -> Any:
        pass

    def decode1(self, obj: Any) -> Any:
        pass

    # Class Methods End
