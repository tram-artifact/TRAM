from __future__ import annotations

# Imports Begin
import io
from io import BytesIO
from typing import BinaryIO
from src.main.org.apache.commons.codec.binary.BaseNCodecOutputStream import (
    BaseNCodecOutputStream,
)

# Imports End


class Base64OutputStream(BaseNCodecOutputStream):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def Base64OutputStream0(out: io.BytesIO) -> "BaseNCodecOutputStream":
        pass

    @staticmethod
    def Base64OutputStream1(out: BytesIO, doEncode: bool) -> "BaseNCodecOutputStream":
        pass

    @staticmethod
    def Base64OutputStream2(
        out: BytesIO, doEncode: bool, lineLength: int, lineSeparator: bytes
    ) -> "BaseNCodecOutputStream":
        pass

    def __init__(
        self,
        out: BinaryIO,
        doEncode: bool,
        lineLength: int,
        lineSeparator: bytes,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    # Class Methods End
