from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List, Tuple

# Imports End


class LanguageGuessingTest(unittest.TestCase):

    # Class Fields Begin
    __lang: "Lang" = None
    __language: str = None
    __name: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def data() -> List[Tuple[str, str]]:
        pass

    def __init__(self, name: str, language: str) -> None:
        pass

    def testLanguageGuessing_test0_decomposed(self) -> None:
        pass

    def testLanguageGuessing_test1_decomposed(self) -> None:
        pass

    # Class Methods End
