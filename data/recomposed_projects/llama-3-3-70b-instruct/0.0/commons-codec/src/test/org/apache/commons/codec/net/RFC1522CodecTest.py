from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Union
from src.main.org.apache.commons.codec.net.RFC1522Codec import RFC1522Codec

# Imports End


class RFC1522CodecTest(unittest.TestCase):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __assertExpectedDecoderException(self, s: str) -> None:
        pass

    def testNullInput_test0_decomposed(self) -> None:
        pass

    def testNullInput_test1_decomposed(self) -> None:
        pass

    def testNullInput_test2_decomposed(self) -> None:
        pass

    def testDecodeInvalid_test0_decomposed(self) -> None:
        pass

    # Class Methods End


class RFC1522TestCodec(RFC1522Codec):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def _doDecoding(self, bytes_: bytes) -> bytes:
        pass

    def _doEncoding(self, bytes_: bytes) -> bytes:
        pass

    def _getEncoding(self) -> str:
        pass

    # Class Methods End
