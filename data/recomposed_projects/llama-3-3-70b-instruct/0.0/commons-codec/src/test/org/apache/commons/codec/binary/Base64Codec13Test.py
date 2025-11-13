from __future__ import annotations

# Imports Begin
import unittest
import pytest
import typing
from typing import List
import codecs

# Imports End


class Base64Codec13Test(unittest.TestCase):

    # Class Fields Begin
    __STRINGS: list[str] = None
    __CHUNKED_STRINGS: list[str] = None
    __BYTES: typing.List[bytes] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __initSTRINGS() -> None:
        pass

    @staticmethod
    def __initCHUNKED_STRINGS() -> None:
        pass

    @staticmethod
    def __initBYTES() -> None:
        pass

    @staticmethod
    def __utf8(s: str) -> bytes:
        pass

    def testEncoder_test0_decomposed(self) -> None:
        pass

    def testEncoder_test1_decomposed(self) -> None:
        pass

    def testDecoder_test0_decomposed(self) -> None:
        pass

    def testDecoder_test1_decomposed(self) -> None:
        pass

    def testBinaryEncoder_test0_decomposed(self) -> None:
        pass

    def testBinaryEncoder_test1_decomposed(self) -> None:
        pass

    def testBinaryDecoder_test0_decomposed(self) -> None:
        pass

    def testBinaryDecoder_test1_decomposed(self) -> None:
        pass

    def testStaticEncode_test0_decomposed(self) -> None:
        pass

    def testStaticDecode_test0_decomposed(self) -> None:
        pass

    def testStaticEncodeChunked_test0_decomposed(self) -> None:
        pass

    def testStaticDecodeChunked_test0_decomposed(self) -> None:
        pass

    # Class Methods End
