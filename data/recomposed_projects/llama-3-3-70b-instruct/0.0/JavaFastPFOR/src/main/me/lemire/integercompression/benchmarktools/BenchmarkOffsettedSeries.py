from __future__ import annotations

# Imports Begin
import io
from typing import List
import numpy as np
from io import StringIO
import typing
import random
import math
import numpy as np
from typing import List
import pathlib

# Imports End


class BenchmarkOffsettedSeries:

    # Class Fields Begin
    __DEFAULT_MEAN: int = None
    __DEFAULT_RANGE: int = None
    __DEFAULT_REPEAT: int = None
    __DEFAULT_WARMUP: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def run(csvWriter: io.StringIO, count: int, length: int) -> None:
        pass

    @staticmethod
    def __benchmarkSine(
        csvWriter: io.TextIOWrapper,
        codecs: List[IntegerCODEC],
        count: int,
        length: int,
        mean: int,
        range_: int,
        freq: int,
    ) -> None:
        pass

    @staticmethod
    def __benchmark0(
        csvWriter: io.TextIOWrapper,
        codecs: List[IntegerCODEC],
        count: int,
        length: int,
        mean: int,
        range_: int,
    ) -> None:
        pass

    @staticmethod
    def __benchmark1(
        csvWriter: StringIO,
        dataName: str,
        codecs: List[IntegerCODEC],
        data: list[list[int]] or np.ndarray,
        repeat: int,
        warmup: int,
    ) -> None:
        pass

    @staticmethod
    def __benchmark2(
        csvWriter: io.StringIO,
        dataName: str,
        codecName: str,
        codec: "IntegerCODEC",
        data: list[list[int]],
        repeat: int,
    ) -> None:
        pass

    @staticmethod
    def __checkArray(
        expected: typing.List[int],
        actualArray: list[int],
        actualLen: int,
        codec: "IntegerCODEC",
    ) -> None:
        pass

    @staticmethod
    def __compress(
        logger: "PerformanceLogger",
        codec: "IntegerCODEC",
        src: list[int],
        dst: list[int],
    ) -> int:
        pass

    @staticmethod
    def __decompress(
        logger: "PerformanceLogger",
        codec: "IntegerCODEC",
        src: list[int],
        srcLen: int,
        dst: list[int],
    ) -> int:
        pass

    @staticmethod
    def __getMaxLen(data: List[List[int]]) -> int:
        pass

    @staticmethod
    def __generateSineDataChunks(
        seed: int, count: int, length: int, mean: int, range_: int, freq: int
    ) -> list[list[int]]:
        pass

    @staticmethod
    def __generateDataChunks(
        seed: int, count: int, length: int, mean: int, range_: int
    ) -> list[list[int]]:
        pass

    @staticmethod
    def __deltaDataChunks(src: List[List[int]]) -> List[List[int]]:
        pass

    @staticmethod
    def __sortDataChunks(src: List[List[int]]) -> typing.List[typing.List[int]]:
        pass

    @staticmethod
    def main(args: List[str]) -> None:
        pass

    # Class Methods End
