from __future__ import annotations

# Imports Begin
import unittest
import pytest
import numpy as np
from io import BytesIO
import io

# Imports End


class QuotedPrintableDecoderTestCase(unittest.TestCase):

    # Class Fields Begin
    __US_ASCII_CHARSET: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __assertEncoded(clearText: str, encoded: str) -> None:
        pass

    @staticmethod
    def __assertIOException(messageText: str, encoded: str) -> None:
        pass

    def emptyDecode_test0_decomposed(self) -> None:
        pass

    def plainDecode_test0_decomposed(self) -> None:
        pass

    def basicEncodeDecode_test0_decomposed(self) -> None:
        pass

    def invalidQuotedPrintableEncoding_test0_decomposed(self) -> None:
        pass

    def unsafeDecode_test0_decomposed(self) -> None:
        pass

    def unsafeDecodeLowerCase_test0_decomposed(self) -> None:
        pass

    def invalidCharDecode_test0_decomposed(self) -> None:
        pass

    def softLineBreakDecode_test0_decomposed(self) -> None:
        pass

    def invalidSoftBreak1_test0_decomposed(self) -> None:
        pass

    def invalidSoftBreak2_test0_decomposed(self) -> None:
        pass

    def truncatedEscape_test0_decomposed(self) -> None:
        pass

    # Class Methods End
