from __future__ import annotations

# Imports Begin
from abc import ABC
import unittest
import pytest
from typing import TypeVar, Any
from typing import List
from locale import LC_ALL, setlocale

# Imports End


class StringEncoderAbstractTest(ABC, unittest.TestCase):

    # Class Fields Begin
    _stringEncoder: Any = None
    # Class Fields End

    # Class Methods Begin
    def checkEncoding(self, expected: str, source: str) -> None:
        pass

    def _checkEncodings(self, data: list[list[str]]) -> None:
        pass

    def _checkEncodingVariations(self, expected: str, data: str) -> None:
        pass

    def _createStringEncoder(self) -> Any:
        pass

    def getStringEncoder(self) -> Any:
        pass

    def testEncodeEmpty_test0_decomposed(self) -> None:
        pass

    def testEncodeEmpty_test1_decomposed(self) -> None:
        pass

    def testEncodeNull_test0_decomposed(self) -> None:
        pass

    def testEncodeNull_test1_decomposed(self) -> None:
        pass

    def testEncodeWithInvalidObject_test0_decomposed(self) -> None:
        pass

    def testEncodeWithInvalidObject_test1_decomposed(self) -> None:
        pass

    def testLocaleIndependence_test0_decomposed(self) -> None:
        pass

    def testLocaleIndependence_test1_decomposed(self) -> None:
        pass

    # Class Methods End
