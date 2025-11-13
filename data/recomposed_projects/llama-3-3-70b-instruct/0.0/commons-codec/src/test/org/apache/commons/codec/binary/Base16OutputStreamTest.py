from __future__ import annotations

# Imports Begin
import unittest
import pytest
from io import BytesIO
import typing

# Imports End


class Base16OutputStreamTest(unittest.TestCase):

    # Class Fields Begin
    __STRING_FIXTURE: str = None
    # Class Fields End

    # Class Methods Begin
    def __testByChunk0(self, encoded: bytes, decoded: bytes) -> None:
        pass

    def __testByChunk1(self, encoded: bytes, decoded: bytes, lowerCase: bool) -> None:
        pass

    def __testByteByByte0(self, encoded: bytes, decoded: bytes) -> None:
        pass

    def __testByteByByte1(
        self, encoded: bytes, decoded: bytes, lowerCase: bool
    ) -> None:
        pass

    def testBase16EmptyOutputStream_test0_decomposed(self) -> None:
        pass

    def testBase16EmptyOutputStream_test1_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByChunk_test0_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByChunk_test1_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByChunk_test2_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByChunk_test3_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByChunk_test4_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByChunk_test5_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByteByByte_test0_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByteByByte_test1_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByteByByte_test2_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByteByByte_test3_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByteByByte_test4_decomposed(self) -> None:
        pass

    def testBase16OutputStreamByteByByte_test5_decomposed(self) -> None:
        pass

    def testWriteOutOfBounds_test0_decomposed(self) -> None:
        pass

    def testWriteToNullCoverage_test0_decomposed(self) -> None:
        pass

    # Class Methods End
