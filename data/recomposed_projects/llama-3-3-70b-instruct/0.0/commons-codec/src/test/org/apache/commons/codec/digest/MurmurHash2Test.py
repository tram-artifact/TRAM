from __future__ import annotations

# Imports Begin
import unittest
import pytest
import numpy as np

# Imports End


class MurmurHash2Test(unittest.TestCase):

    # Class Fields Begin
    results32_standard: list[int] = None
    results32_seed: list[int] = None
    results64_standard: np.ndarray = None
    results64_seed: np.ndarray = None
    text: str = None
    input: list[list[int]] = None
    # Class Fields End

    # Class Methods Begin
    def testHash32ByteArrayIntInt_test0_decomposed(self) -> None:
        pass

    def testHash32ByteArrayInt_test0_decomposed(self) -> None:
        pass

    def testHash32String_test0_decomposed(self) -> None:
        pass

    def testHash32String_test1_decomposed(self) -> None:
        pass

    def testHash32StringIntInt_test0_decomposed(self) -> None:
        pass

    def testHash32StringIntInt_test1_decomposed(self) -> None:
        pass

    def testHash32StringIntInt_test2_decomposed(self) -> None:
        pass

    def testHash64ByteArrayIntInt_test0_decomposed(self) -> None:
        pass

    def testHash64ByteArrayInt_test0_decomposed(self) -> None:
        pass

    def testHash64String_test0_decomposed(self) -> None:
        pass

    def testHash64String_test1_decomposed(self) -> None:
        pass

    def testHash64StringIntInt_test0_decomposed(self) -> None:
        pass

    def testHash64StringIntInt_test1_decomposed(self) -> None:
        pass

    def testHash64StringIntInt_test2_decomposed(self) -> None:
        pass

    # Class Methods End
