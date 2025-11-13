from __future__ import annotations

# Imports Begin
from typing import BinaryIO
from io import BytesIO
import io
from src.main.org.apache.commons.codec.binary.BaseNCodecOutputStream import (
    BaseNCodecOutputStream,
)

# Imports End


class Base16OutputStream(BaseNCodecOutputStream):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        out: BinaryIO,
        doEncode: bool,
        lowerCase: bool,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    @staticmethod
    def Base16OutputStream1(
        out: BytesIO, doEncode: bool, lowerCase: bool
    ) -> "Base16OutputStream":
        pass

    @staticmethod
    def Base16OutputStream2(out: BinaryIO, doEncode: bool) -> "Base16OutputStream":
        pass

    @staticmethod
    def Base16OutputStream3(out: io.BytesIO) -> "Base16OutputStream":
        pass

    # Class Methods End
