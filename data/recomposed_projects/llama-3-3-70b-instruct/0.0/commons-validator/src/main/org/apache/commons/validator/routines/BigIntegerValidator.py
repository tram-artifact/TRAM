from __future__ import annotations

# Imports Begin
from typing import Literal
from typing import Union
from decimal import Decimal
from locale import LC_ALL, setlocale
from decimal import Decimal, getcontext
from typing import TypeAlias
from typing import Any
from numbers import Number
from src.main.org.apache.commons.validator.routines.AbstractNumberValidator import (
    AbstractNumberValidator,
)

# Imports End


class BigIntegerValidator(AbstractNumberValidator):

    # Class Fields Begin
    __serialVersionUID: int = None
    __VALIDATOR: "BigIntegerValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "BigIntegerValidator":
        pass

    def __init__(self, strict: bool, formatType: int) -> None:
        pass

    @staticmethod
    def BigIntegerValidator1() -> "BigIntegerValidator":
        pass

    def validate0(self, value: str) -> Decimal:
        pass

    def validate1(self, value: str, pattern: str) -> Decimal:
        pass

    def validate2(self, value: str, locale: str) -> Decimal:
        pass

    def validate3(self, value: str, pattern: str, locale: str) -> Decimal:
        pass

    def isInRange(self, value: int, min_: int, max_: int) -> bool:
        pass

    def minValue(self, value: Decimal, min_: int) -> bool:
        pass

    def maxValue(self, value: Decimal, max_: int) -> bool:
        pass

    def _processParsedValue(self, value: Any, formatter: Number) -> Any:
        pass

    # Class Methods End
