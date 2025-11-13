from __future__ import annotations

# Imports Begin
from numpy import ndarray
import numpy as np

# Imports End


class VectorBitPackerTerse:

    # Class Fields Begin
    SPECIES_512: ndarray = None
    SPECIES_256: ndarray = None
    VLEN_512: int = None
    VLEN_256: int = None
    BLOCK_SIZE: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __fastpackOddBit(
        in_: np.ndarray,
        inpos: np.int32,
        out: np.ndarray,
        outpos: np.int32,
        b: np.int32,
        ho: np.ndarray,
        lc: np.ndarray,
    ) -> None:
        pass

    @staticmethod
    def __fastpackOddBitNoMask(
        in_: np.ndarray,
        inpos: np.int32,
        out: np.ndarray,
        outpos: np.int32,
        b: np.int32,
        ho: np.ndarray,
        lc: np.ndarray,
    ) -> None:
        pass

    @staticmethod
    def __fastUnpackOddBit(
        in_: np.ndarray,
        inpos: int,
        out: np.ndarray,
        outpos: np.int32,
        b: np.int32,
        lo: np.ndarray,
        masks: np.ndarray,
        lc: np.ndarray,
    ) -> None:
        pass

    @staticmethod
    def __fastpackEvenBit(
        in_: np.ndarray,
        inpos: np.int32,
        out: np.ndarray,
        outpos: np.int32,
        b: np.int32,
        ho: np.ndarray,
        lc: np.ndarray,
    ) -> None:
        pass

    @staticmethod
    def __fastpackEvenBitNoMask(
        in_: np.ndarray,
        inpos: np.int32,
        out: np.ndarray,
        outpos: np.int32,
        b: np.int32,
        ho: np.ndarray,
        lc: np.ndarray,
    ) -> None:
        pass

    @staticmethod
    def __fastUnpackEventBit(
        in_: np.ndarray,
        inpos: np.int32,
        out: np.ndarray,
        outpos: np.int32,
        b: np.int32,
        lo: np.ndarray,
        masks: np.ndarray,
        lc: np.ndarray,
    ) -> None:
        pass

    @staticmethod
    def slowpack(
        in_: list[int], inpos: int, inlen: int, out: list[int], outpos: int, b: int
    ) -> int:
        pass

    @staticmethod
    def slowunpack(
        in_: list[int], inpos: int, out: list[int], outpos: int, outlen: int, b: int
    ) -> int:
        pass

    @staticmethod
    def numCompressedInts(n: int, b: int) -> int:
        pass

    @staticmethod
    def fastpack(
        in_: list[int], inpos: int, out: list[int], outpos: int, b: int
    ) -> None:
        pass

    @staticmethod
    def fastpackNoMask(
        in_: list[int], inpos: int, out: list[int], outpos: int, b: int
    ) -> None:
        pass

    @staticmethod
    def fastunpack(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int, b: int
    ) -> None:
        pass

    # Class Methods End
