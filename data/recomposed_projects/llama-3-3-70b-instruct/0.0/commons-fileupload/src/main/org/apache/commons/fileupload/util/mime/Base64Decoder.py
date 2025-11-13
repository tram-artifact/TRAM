from __future__ import annotations

# Imports Begin
import numpy as np
from io import BytesIO
import io

# Imports End


class Base64Decoder:

    # Class Fields Begin
    __PADDING: int = None
    __DECODING_TABLE: bytes = None
    __INVALID_BYTE: int = None
    __PAD_BYTE: int = None
    __MASK_BYTE_UNSIGNED: int = None
    __INPUT_BYTES_PER_CHUNK: int = None
    __ENCODING_TABLE: bytes = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    @staticmethod
    def decode(data: bytes, out: BytesIO) -> int:
        pass

    # Class Methods End
