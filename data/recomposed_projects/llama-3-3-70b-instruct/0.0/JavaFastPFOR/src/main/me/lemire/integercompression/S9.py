from __future__ import annotations

# Imports Begin
import typing
import numpy as np

# Imports End


class S9:

    # Class Fields Begin
    __bitLength: int = None
    __codeNum: list[int] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def estimatecompress(in_: typing.List[int], currentPos: int, inlength: int) -> int:
        pass

    @staticmethod
    def compress(
        in_: typing.List[int], currentPos: int, inlength: int, out: int, tmpoutpos: int
    ) -> int:
        pass

    @staticmethod
    def uncompress(
        in_: list[int],
        tmpinpos: int,
        inlength: int,
        out: list[int],
        currentPos: int,
        outlength: int,
    ) -> None:
        pass

    # Class Methods End
