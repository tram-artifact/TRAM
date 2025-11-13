from __future__ import annotations

# Imports Begin
import io
from src.main.org.apache.commons.codec.binary.BaseNCodecInputStream import (
    BaseNCodecInputStream,
)

# Imports End


class Base32InputStream(BaseNCodecInputStream):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def Base32InputStream0(in_: io.BytesIO) -> "BaseNCodecInputStream":
        pass

    @staticmethod
    def Base32InputStream1(in_: io.BytesIO, doEncode: bool) -> "BaseNCodecInputStream":
        pass

    @staticmethod
    def Base32InputStream2(
        input_: io.BytesIO, doEncode: bool, lineLength: int, lineSeparator: bytes
    ) -> "BaseNCodecInputStream":
        pass

    def __init__(
        self,
        input_: io.BytesIO,
        doEncode: bool,
        lineLength: int,
        lineSeparator: bytes,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    # Class Methods End
