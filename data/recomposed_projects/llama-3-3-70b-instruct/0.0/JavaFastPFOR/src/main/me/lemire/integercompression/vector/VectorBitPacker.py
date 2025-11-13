from __future__ import annotations

# Imports Begin
from numpy import ndarray
import numpy as np
import array

# Imports End


class VectorBitPacker:

    # Class Fields Begin
    __SPECIES_512: ndarray = None
    __SPECIES_256: ndarray = None
    __VLEN_512: int = None
    __VLEN_256: int = None
    __BLOCK_SIZE: int = None
    __MASK_1: np.ndarray = None
    __MASK_2: np.ndarray = None
    __MASK_3: np.ndarray = None
    __MASK_4: np.ndarray = None
    __MASK_5: np.ndarray = None
    __MASK_6: np.ndarray = None
    __MASK_7: np.ndarray = None
    __MASK_8: np.ndarray = None
    __MASK_9: np.ndarray = None
    __MASK_10: np.ndarray = None
    __MASK_11: np.ndarray = None
    __MASK_12: np.ndarray = None
    __MASK_13: np.ndarray = None
    __MASK_14: np.ndarray = None
    __MASK_15: np.ndarray = None
    __MASK_16: np.ndarray = None
    __MASK_17: np.ndarray = None
    __MASK_18: np.ndarray = None
    __MASK_19: np.ndarray = None
    __MASK_20: np.ndarray = None
    __MASK_21: np.ndarray = None
    __MASK_22: np.ndarray = None
    __MASK_23: np.ndarray = None
    __MASK_24: np.ndarray = None
    __MASK_25: np.ndarray = None
    __MASK_26: np.ndarray = None
    __MASK_27: np.ndarray = None
    __MASK_28: np.ndarray = None
    __MASK_29: np.ndarray = None
    __MASK_30: np.ndarray = None
    __MASK_31: np.ndarray = None
    # Class Fields End

    # Class Methods Begin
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
        in_: list[int], inpos: int, out: list[int], outpos: int, b: int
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
    def __fastpack1(in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack2(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack3(in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack4(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack5(in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack6(
        in_: np.ndarray, inpos: np.int32, out: list[int], outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack7(in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack8(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack9(
        in_: array.array, inpos: int, out: array.array, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastpack10(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack11(in_: list[int], inpos: int, out: list[int], outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack12(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack13(
        in_: list[int], inpos: np.int32, out: list[int], outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastpack14(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack15(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack16(in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack17(in_: list[int], inpos: int, out: list[int], outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack18(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack19(in_: np.ndarray, inpos: int, out: list[int], outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack20(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack21(in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack22(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack23(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack24(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack25(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack26(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack27(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack28(in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int) -> None:
        pass

    @staticmethod
    def __fastpack29(
        in_: list[int], inpos: int, out: list[int], outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack30(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpack31(in_: list[int], inpos: int, out: list[int], outpos: int) -> None:
        pass

    @staticmethod
    def __fastpackNoMask1(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask2(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask3(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask4(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask5(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask6(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask7(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask8(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask9(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask10(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask11(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask12(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask13(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask14(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask15(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask16(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask17(
        in_: list[int], inpos: int, out: list[int], outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask18(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask19(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask20(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask21(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask22(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask23(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask24(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask25(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask26(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask27(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask28(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask29(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask30(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastpackNoMask31(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack1(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack2(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack3(in_: list[int], inpos: int, out: list[int], outpos: int) -> None:
        pass

    @staticmethod
    def __fastunpack4(
        in_: np.ndarray, inpos: np.int32, out: list[int], outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack5(
        in_: np.ndarray, inpos: int, out: array.array, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack6(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack7(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack8(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack9(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack10(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack11(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack12(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack13(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack14(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack15(
        in_: array.array, inpos: np.int32, out: list[int], outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack16(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack17(
        in_: array.array, inpos: int, out: list[int], outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack18(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack19(
        in_: array.array, inpos: int, out: list[int], outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack20(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack21(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack22(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack23(
        in_: np.ndarray, inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack24(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack25(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack26(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack27(
        in_: np.ndarray, inpos: int, out: list[int], outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack28(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack29(
        in_: array.array, inpos: int, out: array.array, outpos: int
    ) -> None:
        pass

    @staticmethod
    def __fastunpack30(
        in_: np.ndarray, inpos: np.int32, out: np.ndarray, outpos: np.int32
    ) -> None:
        pass

    @staticmethod
    def __fastunpack31(
        in_: list[int], inpos: int, out: np.ndarray, outpos: int
    ) -> None:
        pass

    # Class Methods End
