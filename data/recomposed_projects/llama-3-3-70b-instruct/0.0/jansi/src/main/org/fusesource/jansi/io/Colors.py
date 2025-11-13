from __future__ import annotations

# Imports Begin
import typing
import numpy as np
import math

# Imports End


class Colors:

    # Class Fields Begin
    __epsilon: float = None
    __kappa: float = None
    DEFAULT_COLORS_256: typing.List[int] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def roundColor0(col: int, max_: int) -> int:
        pass

    @staticmethod
    def roundRgbColor(r: int, g: int, b: int, max_: int) -> int:
        pass

    @staticmethod
    def __roundColor1(color: int, colors: list[int], max_: int) -> int:
        pass

    @staticmethod
    def __cie76(c1: int, c2: int) -> float:
        pass

    @staticmethod
    def __scalar(c1: typing.List[float], c2: typing.List[float]) -> float:
        pass

    @staticmethod
    def __rgb(color: int) -> list[float]:
        pass

    @staticmethod
    def __rgb2cielab0(color: int) -> list[float]:
        pass

    @staticmethod
    def __rgb2cielab1(rgb: list[float]) -> np.ndarray:
        pass

    @staticmethod
    def __rgb2xyz(rgb: list[float]) -> list[float]:
        pass

    @staticmethod
    def __pivotRgb(n: float) -> float:
        pass

    @staticmethod
    def __xyz2lab(xyz: list[float]) -> list[float]:
        pass

    @staticmethod
    def __pivotXyz(n: float) -> float:
        pass

    @staticmethod
    def __sqr(n: float) -> float:
        pass

    # Class Methods End
