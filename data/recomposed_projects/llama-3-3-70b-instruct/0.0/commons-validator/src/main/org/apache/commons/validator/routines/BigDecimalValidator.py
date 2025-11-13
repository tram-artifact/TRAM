from __future__ import annotations

# Imports Begin
from typing import Optional
from decimal import Decimal
from locale import LC_ALL, setlocale
from typing import Union
from numbers import Number
from decimal import Decimal, ROUND_DOWN
from src.main.org.apache.commons.validator.routines.AbstractNumberValidator import (
    AbstractNumberValidator,
)

# Imports End


class BigDecimalValidator(AbstractNumberValidator):

    # Class Fields Begin
    __serialVersionUID: int = None
    __VALIDATOR: "BigDecimalValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "BigDecimalValidator":
        pass

    def __init__(self, strict: bool, formatType: int, allowFractions: bool) -> None:
        pass

    @staticmethod
    def BigDecimalValidator1(strict: bool) -> "BigDecimalValidator":
        pass

    @staticmethod
    def BigDecimalValidator2() -> "BigDecimalValidator":
        pass

    def validate0(self, value: str) -> Decimal:
        pass

    def validate1(self, value: str, pattern: str) -> Decimal:
        pass

    def validate2(self, value: str, locale: str) -> Decimal:
        pass

    def validate3(self, value: str, pattern: str, locale: str) -> Decimal:
        pass

    def isInRange(self, value: Decimal, min_: float, max_: float) -> bool:
        pass

    def minValue(self, value: Decimal, min_: float) -> bool:
        pass

    def maxValue(self, value: Decimal, max_: float) -> bool:
        pass

    def _processParsedValue(self, value: object, formatter: Number) -> object:
        pass

    # Class Methods End
