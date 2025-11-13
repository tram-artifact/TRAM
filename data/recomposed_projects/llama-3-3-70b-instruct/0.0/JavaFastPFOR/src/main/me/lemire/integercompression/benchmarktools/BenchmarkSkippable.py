from __future__ import annotations

# Imports Begin
from typing import List, Any
from typing import Any
import io
import numpy as np
from datetime import datetime
import pathlib

# Imports End


class BenchmarkSkippable:

    # Class Fields Begin
    codecs: List[Any] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __compressWithSkipTable(
        c: Any,
        data: list[int],
        output: list[int],
        outpos: "IntWrapper",
        metadata: list[int],
        blocksize: int,
    ) -> int:
        pass

    @staticmethod
    def __decompressFromSkipTable(
        c: Any,
        compressed: list[int],
        compressedpos: "IntWrapper",
        metadata: list[int],
        blocksize: int,
        data: list[int],
    ) -> int:
        pass

    @staticmethod
    def __testCodec(
        csvLog: io.StringIO,
        sparsity: int,
        c: Any,
        data: np.ndarray,
        repeat: int,
        verbose: bool,
    ) -> None:
        pass

    @staticmethod
    def main(args: str) -> None:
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
