from __future__ import annotations

# Imports Begin
import unittest
import pytest
from io import BytesIO
import typing
from typing import NoReturn

# Imports End


class Base64OutputStreamTest(unittest.TestCase):

    # Class Fields Begin
    __CR_LF: bytes = None
    __LF: bytes = None
    __STRING_FIXTURE: str = None
    # Class Fields End

    # Class Methods Begin
    def __testBase64EmptyOutputStream(self, chunkSize: int) -> None:
        pass

    def __testByChunk(
        self, encoded: bytes, decoded: bytes, chunkSize: int, separator: bytes
    ) -> None:
        pass

    def __testByteByByte(
        self, encoded: bytes, decoded: bytes, chunkSize: int, separator: bytes
    ) -> None:
        pass

    def testCodec98NPE_test0_decomposed(self) -> None:
        pass

    def testCodec98NPE_test1_decomposed(self) -> None:
        pass

    def testCodec98NPE_test2_decomposed(self) -> None:
        pass

    def testCodec98NPE_test3_decomposed(self) -> None:
        pass

    def testCodec98NPE_test4_decomposed(self) -> None:
        pass

    def testBase64EmptyOutputStreamMimeChunkSize_test0_decomposed(self) -> None:
        pass

    def testBase64EmptyOutputStreamPemChunkSize_test0_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test0_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test1_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test2_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test3_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test4_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test5_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test6_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test7_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test8_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByChunk_test9_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test0_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test1_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test2_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test3_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test4_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test5_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test6_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test7_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test8_decomposed(self) -> None:
        pass

    def testBase64OutputStreamByteByByte_test9_decomposed(self) -> None:
        pass

    def testWriteOutOfBounds_test0_decomposed(self) -> None:
        pass

    def testWriteToNullCoverage_test0_decomposed(self) -> None:
        pass

    def testStrictDecoding_test0_decomposed(self) -> None:
        pass

    # Class Methods End
