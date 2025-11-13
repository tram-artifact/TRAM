from __future__ import annotations

# Imports Begin
import io
from io import BytesIO
from typing import Union
from typing import BinaryIO
from src.main.org.apache.commons.codec.binary.BaseNCodecOutputStream import (
    BaseNCodecOutputStream,
)

# Imports End


class Base32OutputStream(BaseNCodecOutputStream):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def Base32OutputStream0(out: io.BytesIO) -> "BaseNCodecOutputStream":
        pass

    @staticmethod
    def Base32OutputStream1(out: BytesIO, doEncode: bool) -> "BaseNCodecOutputStream":
        pass

    @staticmethod
    def Base32OutputStream2(
        ouput: BytesIO, doEncode: bool, lineLength: int, lineSeparator: bytes
    ) -> "BaseNCodecOutputStream":
        pass

    def __init__(
        self,
        ouput: BinaryIO,
        doEncode: bool,
        lineLength: int,
        lineSeparator: bytes,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    # Class Methods End
