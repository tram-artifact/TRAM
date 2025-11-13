from __future__ import annotations

# Imports Begin
import io
from src.main.org.apache.commons.codec.binary.BaseNCodecInputStream import (
    BaseNCodecInputStream,
)

# Imports End


class Base64InputStream(BaseNCodecInputStream):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def Base64InputStream0(in_: io.BytesIO) -> "BaseNCodecInputStream":
        pass

    @staticmethod
    def Base64InputStream1(in_: io.BytesIO, doEncode: bool) -> "BaseNCodecInputStream":
        pass

    @staticmethod
    def Base64InputStream2(
        in_: io.BytesIO, doEncode: bool, lineLength: int, lineSeparator: bytes
    ) -> "BaseNCodecInputStream":
        pass

    def __init__(
        self,
        in_: io.BytesIO,
        doEncode: bool,
        lineLength: int,
        lineSeparator: bytes,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    # Class Methods End
