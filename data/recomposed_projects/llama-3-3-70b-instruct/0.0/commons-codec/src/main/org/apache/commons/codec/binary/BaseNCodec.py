from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.BinaryEncoder import BinaryEncoder
from src.main.org.apache.commons.codec.BinaryDecoder import BinaryDecoder
from abc import ABC
import sys
import ctypes
import array
import numpy as np
from typing import Any
from typing import Union

# Imports End


class BaseNCodec(BinaryEncoder, BinaryDecoder, ABC):

    # Class Fields Begin
    EOF: int = None
    MIME_CHUNK_SIZE: int = None
    PEM_CHUNK_SIZE: int = None
    __DEFAULT_BUFFER_RESIZE_FACTOR: int = None
    __DEFAULT_BUFFER_SIZE: int = None
    __MAX_BUFFER_SIZE: int = None
    _MASK_8BITS: int = None
    _PAD_DEFAULT: int = None
    _DECODING_POLICY_DEFAULT: "CodecPolicy" = None
    CHUNK_SEPARATOR: bytes = None
    _PAD: int = None
    _pad: int = None
    __unencodedBlockSize: int = None
    __encodedBlockSize: int = None
    _lineLength: int = None
    __chunkSeparatorLength: int = None
    __decodingPolicy: "CodecPolicy" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __compareUnsigned(x: ctypes.c_uint, y: ctypes.c_uint) -> ctypes.c_uint:
        pass

    @staticmethod
    def __createPositiveCapacity(minCapacity: int) -> int:
        pass

    @staticmethod
    def getChunkSeparator() -> bytes:
        pass

    @staticmethod
    def _isWhiteSpace(byteToCheck: int) -> bool:
        pass

    @staticmethod
    def __resizeBuffer(context: "Context", minCapacity: int) -> bytearray:
        pass

    def __init__(
        self,
        constructorId: int,
        unencodedBlockSize: int,
        encodedBlockSize: int,
        lineLength: int,
        chunkSeparatorLength: int,
        pad: int,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    def available(self, context: "Context") -> int:
        pass

    def _containsAlphabetOrPad(self, arrayOctet: bytes) -> bool:
        pass

    def decode0(self, pArray: bytes) -> bytes:
        pass

    def decode1(self, pArray: bytes, i: int, length: int, context: "Context") -> None:
        pass

    def decode2(self, obj: Any) -> Any:
        pass

    def decode3(self, pArray: str) -> bytes:
        pass

    def encode0(self, pArray: bytes) -> bytes:
        pass

    def encode1(self, pArray: bytes, offset: int, length: int) -> bytes:
        pass

    def encode2(self, pArray: bytes, i: int, length: int, context: "Context") -> None:
        pass

    def encode3(self, obj: Any) -> Any:
        pass

    def encodeAsString(self, pArray: bytes) -> str:
        pass

    def encodeToString(self, pArray: bytes) -> str:
        pass

    def _ensureBufferSize(self, size: int, context: "Context") -> bytes:
        pass

    def getCodecPolicy(self) -> "CodecPolicy":
        pass

    def _getDefaultBufferSize(self) -> int:
        pass

    def getEncodedLength(self, pArray: bytes) -> int:
        pass

    def hasData(self, context: "Context") -> bool:
        pass

    def _isInAlphabet0(self, value: int) -> bool:
        pass

    def isInAlphabet1(self, arrayOctet: bytes, allowWSPad: bool) -> bool:
        pass

    def isInAlphabet2(self, basen: str) -> bool:
        pass

    def isStrictDecoding(self) -> bool:
        pass

    def readResults(self, b: bytes, bPos: int, bAvail: int, context: "Context") -> int:
        pass

    # Class Methods End


class Context:

    # Class Fields Begin
    ibitWorkArea: int = None
    lbitWorkArea: int = None
    buffer: bytes = None
    pos: int = None
    readPos: int = None
    eof: bool = None
    currentLinePos: int = None
    modulus: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
