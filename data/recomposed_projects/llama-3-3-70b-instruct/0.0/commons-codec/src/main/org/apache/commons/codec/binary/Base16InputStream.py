from __future__ import annotations

# Imports Begin
import io
from src.main.org.apache.commons.codec.binary.BaseNCodecInputStream import (
    BaseNCodecInputStream,
)

# Imports End


class Base16InputStream(BaseNCodecInputStream):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        in_: io.BytesIO,
        doEncode: bool,
        lowerCase: bool,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    @staticmethod
    def Base16InputStream1(
        in_: io.BytesIO, doEncode: bool, lowerCase: bool
    ) -> "Base16InputStream":
        pass

    @staticmethod
    def Base16InputStream2(in_: io.BytesIO, doEncode: bool) -> "Base16InputStream":
        pass

    @staticmethod
    def Base16InputStream3(in_: io.BytesIO) -> "Base16InputStream":
        pass

    # Class Methods End
