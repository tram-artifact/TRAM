from __future__ import annotations

# Imports Begin
import unittest
import pytest
import codecs
import typing

# Imports End


class Blake3TestVectorsTest(unittest.TestCase):

    # Class Fields Begin
    __hasher: "Blake3" = None
    __keyedHasher: "Blake3" = None
    __kdfHasher: "Blake3" = None
    __input: bytes = None
    __hash: bytes = None
    __keyedHash: bytes = None
    __deriveKey: bytes = None
    __KEY: bytes = None
    __CTX: bytes = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def testCases() -> typing.List[typing.List[object]]:
        pass

    def __init__(
        self, inputLength: int, hash_: str, keyedHash: str, deriveKey: str
    ) -> None:
        pass

    def hashArbitraryOutputLength_test0_decomposed(self) -> None:
        pass

    def hashArbitraryOutputLength_test1_decomposed(self) -> None:
        pass

    def hashArbitraryOutputLength_test2_decomposed(self) -> None:
        pass

    def hashTruncatedOutput_test0_decomposed(self) -> None:
        pass

    def hashTruncatedOutput_test1_decomposed(self) -> None:
        pass

    def keyedHashArbitraryOutputLength_test0_decomposed(self) -> None:
        pass

    def keyedHashArbitraryOutputLength_test1_decomposed(self) -> None:
        pass

    def keyedHashArbitraryOutputLength_test2_decomposed(self) -> None:
        pass

    def keyedHashTruncatedOutput_test0_decomposed(self) -> None:
        pass

    def keyedHashTruncatedOutput_test1_decomposed(self) -> None:
        pass

    def keyDerivation_test0_decomposed(self) -> None:
        pass

    def keyDerivation_test1_decomposed(self) -> None:
        pass

    def keyDerivation_test2_decomposed(self) -> None:
        pass

    def keyDerivation_test3_decomposed(self) -> None:
        pass

    def keyDerivation_test4_decomposed(self) -> None:
        pass

    def keyDerivation_test5_decomposed(self) -> None:
        pass

    # Class Methods End
