from __future__ import annotations

# Imports Begin
import io
from typing import Callable
import numpy as np
from typing import NoReturn

# Imports End


class BaseNCodecInputStream:

    # Class Fields Begin
    __baseNCodec: "BaseNCodec" = None
    __doEncode: bool = None
    __singleByte: bytes = None
    __buf: bytes = None
    __context: "Context" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, input_: io.BytesIO, baseNCodec: "BaseNCodec", doEncode: bool
    ) -> None:
        pass

    def available(self) -> int:
        pass

    def isStrictDecoding(self) -> bool:
        pass

    def mark(self, readLimit: int) -> None:
        pass

    def markSupported(self) -> bool:
        pass

    def read0(self) -> int:
        pass

    def read1(self, array: int, offset: int, len_: int) -> int:
        pass

    def reset(self) -> None:
        pass

    def skip(self, n: int) -> int:
        pass

    # Class Methods End
