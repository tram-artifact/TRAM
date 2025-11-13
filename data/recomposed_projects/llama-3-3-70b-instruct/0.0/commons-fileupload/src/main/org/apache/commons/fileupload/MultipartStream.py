from __future__ import annotations

# Imports Begin
import array
import io
import numpy as np
import struct
from io import BytesIO
import codecs

# Imports End


class MultipartStream:

    # Class Fields Begin
    CR: int = None
    LF: int = None
    DASH: int = None
    HEADER_PART_SIZE_MAX: int = None
    _DEFAULT_BUFSIZE: int = None
    _HEADER_SEPARATOR: bytes = None
    _FIELD_SEPARATOR: bytes = None
    _STREAM_TERMINATOR: bytes = None
    _BOUNDARY_PREFIX: bytes = None
    __input: io.BytesIO = None
    __boundaryLength: int = None
    __keepRegion: int = None
    __boundary: bytes = None
    __boundaryTable: list[int] = None
    __bufSize: int = None
    __buffer: bytes = None
    __head: int = None
    __tail: int = None
    __headerEncoding: str = None
    __notifier: "ProgressNotifier" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def MultipartStream0() -> "MultipartStream":
        pass

    @staticmethod
    def MultipartStream1(
        input_: io.BytesIO, boundary: bytes, bufSize: int
    ) -> "MultipartStream":
        pass

    def __init__(
        self,
        input_: io.BytesIO,
        boundary: bytes,
        bufSize: int,
        pNotifier: "ProgressNotifier",
    ) -> None:
        pass

    @staticmethod
    def MultipartStream2(
        input_: io.BytesIO, boundary: bytes, pNotifier: "ProgressNotifier"
    ) -> "MultipartStream":
        pass

    @staticmethod
    def MultipartStream3(input_: io.BytesIO, boundary: bytes) -> "MultipartStream":
        pass

    def getHeaderEncoding(self) -> str:
        pass

    def setHeaderEncoding(self, encoding: str) -> None:
        pass

    def readByte(self) -> int:
        pass

    def readBoundary(self) -> bool:
        pass

    def setBoundary(self, boundary: bytes) -> None:
        pass

    def __computeBoundaryTable(self) -> None:
        pass

    def readHeaders(self) -> str:
        pass

    def newInputStream(self) -> "ItemInputStream":
        pass

    @staticmethod
    def arrayequals(a: bytes, b: bytes, count: int) -> bool:
        pass

    def _findByte(self, value: int, pos: int) -> int:
        pass

    def _findSeparator(self) -> int:
        pass

    # Class Methods End


class ProgressNotifier:

    # Class Fields Begin
    __listener: "ProgressListener" = None
    __contentLength: int = None
    __bytesRead: int = None
    __items: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pListener: "ProgressListener", pContentLength: int) -> None:
        pass

    def noteBytesRead(self, pBytes: int) -> None:
        pass

    def noteItem(self) -> None:
        pass

    def __notifyListener(self) -> None:
        pass

    # Class Methods End


class MalformedStreamException:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, message: str) -> None:
        pass

    # Class Methods End


class IllegalBoundaryException:

    # Class Fields Begin
    __serialVersionUID: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, message: str) -> None:
        pass

    # Class Methods End


class ItemInputStream:

    # Class Fields Begin
    __total: int = None
    __pad: int = None
    __pos: int = None
    __closed: bool = None
    __BYTE_POSITIVE_OFFSET: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def __findSeparator(self) -> None:
        pass

    def getBytesRead(self) -> int:
        pass

    def available(self) -> int:
        pass

    def read(self) -> int:
        pass

    def read0(self) -> int:
        pass

    def read1(self, b: bytes, off: int, len_: int) -> int:
        pass

    def close0(self) -> None:
        pass

    def close1(self, pCloseUnderlying: bool) -> None:
        pass

    def skip(self, bytes_: int) -> int:
        pass

    def __makeAvailable(self) -> int:
        pass

    def isClosed(self) -> bool:
        pass

    # Class Methods End
