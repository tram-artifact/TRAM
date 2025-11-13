from __future__ import annotations

# Imports Begin
from locale import setlocale, LC_ALL
from locale import LC_ALL, setlocale
from typing import Union
from typing import Optional
from typing import Any
from numbers import Number
from decimal import Decimal
from src.main.org.apache.commons.validator.routines.AbstractNumberValidator import (
    AbstractNumberValidator,
)

# Imports End


class FloatValidator(AbstractNumberValidator):

    # Class Fields Begin
    __serialVersionUID: int = None
    __VALIDATOR: "FloatValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "FloatValidator":
        pass

    def __init__(self, strict: bool, formatType: int) -> None:
        pass

    @staticmethod
    def FloatValidator1() -> "FloatValidator":
        pass

    def validate0(self, value: str) -> float:
        pass

    def validate1(self, value: str, pattern: str) -> Union[float, None]:
        pass

    def validate2(self, value: str, locale: str) -> Optional[float]:
        pass

    def validate3(self, value: str, pattern: str, locale: str) -> float:
        pass

    def isInRange0(self, value: float, min_: float, max_: float) -> bool:
        pass

    def isInRange1(self, value: float, min_: float, max_: float) -> bool:
        pass

    def minValue0(self, value: float, min_: float) -> bool:
        pass

    def minValue1(self, value: float, min_: float) -> bool:
        pass

    def maxValue0(self, value: float, max_: float) -> bool:
        pass

    def maxValue1(self, value: float, max_: float) -> bool:
        pass

    def _processParsedValue(self, value: Any, formatter: Number) -> Any:
        pass

    # Class Methods End
