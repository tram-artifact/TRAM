from __future__ import annotations

# Imports Begin
import unittest
import pytest
import io
from io import BytesIO

# Imports End


class Base16InputStreamTest(unittest.TestCase):

    # Class Fields Begin
    __ENCODED_B16: str = None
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

    def testAvailable_test0_decomposed(self) -> None:
        pass

    def testAvailable_test1_decomposed(self) -> None:
        pass

    def testBase16EmptyInputStream_test0_decomposed(self) -> None:
        pass

    def testBase16EmptyInputStream_test1_decomposed(self) -> None:
        pass

    def testMarkSupported_test0_decomposed(self) -> None:
        pass

    def testMarkSupported_test1_decomposed(self) -> None:
        pass

    def testRead0_test0_decomposed(self) -> None:
        pass

    def testRead0_test1_decomposed(self) -> None:
        pass

    def testReadNull_test0_decomposed(self) -> None:
        pass

    def testReadNull_test1_decomposed(self) -> None:
        pass

    def testReadOutOfBounds_test0_decomposed(self) -> None:
        pass

    def testReadOutOfBounds_test1_decomposed(self) -> None:
        pass

    def testSkipBig_test0_decomposed(self) -> None:
        pass

    def testSkipBig_test1_decomposed(self) -> None:
        pass

    def testSkipNone_test0_decomposed(self) -> None:
        pass

    def testSkipNone_test1_decomposed(self) -> None:
        pass

    def testSkipPastEnd_test0_decomposed(self) -> None:
        pass

    def testSkipPastEnd_test1_decomposed(self) -> None:
        pass

    def testSkipToEnd_test0_decomposed(self) -> None:
        pass

    def testSkipToEnd_test1_decomposed(self) -> None:
        pass

    def testSkipWrongArgument_test0_decomposed(self) -> None:
        pass

    def testSkipWrongArgument_test1_decomposed(self) -> None:
        pass

    # Class Methods End
