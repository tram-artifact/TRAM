from __future__ import annotations

# Imports Begin
import io
import numpy as np
from datetime import datetime
import pathlib
import decimal
from typing import List

# Imports End


class Benchmark:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __testCodec(
        csvLog: io.TextIOWrapper,
        sparsity: int,
        c: "IntegerCODEC",
        data: np.ndarray,
        repeat: int,
        verbose: bool,
    ) -> None:
        pass

    @staticmethod
    def __testByteCodec(
        csvLog: io.StringIO,
        sparsity: int,
        c: "ByteIntegerCODEC",
        data: np.ndarray,
        repeat: int,
        verbose: bool,
    ) -> None:
        pass

    @staticmethod
    def main(args: str) -> None:
        pass

    @staticmethod
    def testKamikaze(data: np.ndarray, repeat: int, verbose: bool) -> None:
        pass

    @staticmethod
    def __generateTestData(
        dataGen: "ClusteredDataGenerator", N: int, nbr: int, sparsity: int
    ) -> list[np.ndarray]:
        pass

    @staticmethod
    def __test(csvLog: io.StringIO, N: int, nbr: int, repeat: int) -> None:
        pass

    # Class Methods End
