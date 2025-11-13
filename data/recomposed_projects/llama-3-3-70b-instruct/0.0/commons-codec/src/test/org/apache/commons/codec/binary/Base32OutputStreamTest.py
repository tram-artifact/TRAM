from __future__ import annotations

# Imports Begin
import unittest
import pytest
from io import BytesIO
import typing
from typing import NoReturn

# Imports End


class Base32OutputStreamTest(unittest.TestCase):

    # Class Fields Begin
    __CR_LF: bytes = None
    __LF: bytes = None
    # Class Fields End

    # Class Methods Begin
    def __testBase32EmptyOutputStream(self, chunkSize: int) -> None:
        pass

    def __testByChunk(
        self, encoded: bytes, decoded: bytes, chunkSize: int, separator: bytes
    ) -> None:
        pass

    def __testByteByByte(
        self, encoded: bytes, decoded: bytes, chunkSize: int, separator: bytes
    ) -> None:
        pass

    def testBase32EmptyOutputStreamMimeChunkSize_test0_decomposed(self) -> None:
        pass

    def testBase32EmptyOutputStreamPemChunkSize_test0_decomposed(self) -> None:
        pass

    def testBase32OutputStreamByChunk_test0_decomposed(self) -> None:
        pass

    def testBase32OutputStreamByChunk_test1_decomposed(self) -> None:
        pass

    def testBase32OutputStreamByChunk_test2_decomposed(self) -> None:
        pass

    def testBase32OutputStreamByChunk_test3_decomposed(self) -> None:
        pass

    def testBase32OutputStreamByteByByte_test0_decomposed(self) -> None:
        pass

    def testBase32OutputStreamByteByByte_test1_decomposed(self) -> None:
        pass

    def testBase32OutputStreamByteByByte_test2_decomposed(self) -> None:
        pass

    def testBase32OutputStreamByteByByte_test3_decomposed(self) -> None:
        pass

    def testWriteOutOfBounds_test0_decomposed(self) -> None:
        pass

    def testWriteToNullCoverage_test0_decomposed(self) -> None:
        pass

    def testStrictDecoding_test0_decomposed(self) -> None:
        pass

    # Class Methods End
