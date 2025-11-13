from __future__ import annotations

# Imports Begin
import array
import numpy as np
from typing import NoReturn
from src.main.org.apache.commons.codec.binary.BaseNCodec import BaseNCodec

# Imports End


class Base32(BaseNCodec):

    # Class Fields Begin
    __HEX_ENCODE_TABLE: bytes = None
    __MASK_5BITS: int = None
    __MASK_4BITS: int = None
    __MASK_3BITS: int = None
    __MASK_2BITS: int = None
    __MASK_1BITS: int = None
    __decodeSize: int = None
    __decodeTable: bytes = None
    __encodeSize: int = None
    __encodeTable: bytes = None
    __lineSeparator: bytes = None
    __BITS_PER_ENCODED_BYTE: int = None
    __BYTES_PER_ENCODED_BLOCK: int = None
    __BYTES_PER_UNENCODED_BLOCK: int = None
    __DECODE_TABLE: bytes = None
    __ENCODE_TABLE: bytes = None
    __HEX_DECODE_TABLE: bytes = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def Base320() -> "Base32":
        pass

    @staticmethod
    def Base321(useHex: bool) -> "Base32":
        pass

    @staticmethod
    def Base322(useHex: bool, padding: int) -> "Base32":
        pass

    @staticmethod
    def Base323(pad: int) -> "Base32":
        pass

    @staticmethod
    def Base324(lineLength: int) -> "Base32":
        pass

    @staticmethod
    def Base325(lineLength: int, lineSeparator: bytes) -> "Base32":
        pass

    @staticmethod
    def Base326(lineLength: int, lineSeparator: bytes, useHex: bool) -> "Base32":
        pass

    @staticmethod
    def Base327(
        lineLength: int, lineSeparator: bytes, useHex: bool, padding: bytes
    ) -> "Base32":
        pass

    def __init__(
        self,
        lineLength: int,
        lineSeparator: bytes,
        useHex: bool,
        padding: int,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    def decode1(
        self, input_: bytes, inPos: int, inAvail: int, context: "Context"
    ) -> None:
        pass

    def encode2(
        self, input_: bytes, inPos: int, inAvail: int, context: "Context"
    ) -> None:
        pass

    def isInAlphabet0(self, octet: int) -> bool:
        pass

    def __validateCharacter(self, emptyBitsMask: int, context: "Context") -> None:
        pass

    def __validateTrailingCharacters(self) -> None:
        pass

    # Class Methods End
