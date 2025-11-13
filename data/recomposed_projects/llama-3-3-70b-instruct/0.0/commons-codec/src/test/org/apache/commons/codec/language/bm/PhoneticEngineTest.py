from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Final
from typing import List, Tuple

# Imports End


class PhoneticEngineTest(unittest.TestCase):

    # Class Fields Begin
    __concat: bool = None
    __name: str = None
    __nameType: "NameType" = None
    __phoneticExpected: str = None
    __ruleType: "RuleType" = None
    __maxPhonemes: int = None
    __TEN: Final[int] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def data() -> List[Tuple]:
        pass

    def __init__(
        self,
        name: str,
        phoneticExpected: str,
        nameType: "NameType",
        ruleType: "RuleType",
        concat: bool,
        maxPhonemes: int,
    ) -> None:
        pass

    def testEncode_test0_decomposed(self) -> None:
        pass

    def testEncode_test1_decomposed(self) -> None:
        pass

    def testEncode_test2_decomposed(self) -> None:
        pass

    # Class Methods End
