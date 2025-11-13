from __future__ import annotations

# Imports Begin
from abc import ABC
import unittest
import pytest

# Imports End


class BinaryEncoderAbstractTest(ABC, unittest.TestCase):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def _makeEncoder(self) -> "BinaryEncoder":
        pass

    def testEncodeEmpty_test0_decomposed(self) -> None:
        pass

    def testEncodeEmpty_test1_decomposed(self) -> None:
        pass

    def testEncodeNull_test0_decomposed(self) -> None:
        pass

    def testEncodeNull_test1_decomposed(self) -> None:
        pass

    # Class Methods End
