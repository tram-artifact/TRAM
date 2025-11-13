from __future__ import annotations

# Imports Begin
import numpy as np
from src.main.me.lemire.longcompression.LongCODEC import LongCODEC

# Imports End


class LongAs2IntsCodec(LongCODEC):

    # Class Fields Begin
    highPartsCodec: "IntegerCODEC" = None
    lowPartsCodec: "IntegerCODEC" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, highPartsCodec: "IntegerCODEC", lowPartsCodec: "IntegerCODEC"
    ) -> None:
        pass

    @staticmethod
    def LongAs2IntsCodec1() -> "LongAs2IntsCodec":
        pass

    def compress0(
        self,
        in_: np.ndarray,
        inpos: "IntWrapper",
        inlength: int,
        out: np.ndarray,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def uncompress1(
        self,
        in_: np.ndarray,
        inpos: "IntWrapper",
        inlength: int,
        out: np.ndarray,
        outpos: "IntWrapper",
    ) -> None:
        pass

    # Class Methods End
