from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Union
from locale import LC_ALL, setlocale
from numbers import Number
from typing import Optional
from typing import Any
from datetime import datetime
import locale
from decimal import Decimal, ROUND_DOWN
import decimal
from src.main.org.apache.commons.validator.routines.AbstractFormatValidator import (
    AbstractFormatValidator,
)

# Imports End


class AbstractNumberValidator(AbstractFormatValidator, ABC):

    # Class Fields Begin
    __serialVersionUID: int = None
    STANDARD_FORMAT: int = None
    CURRENCY_FORMAT: int = None
    PERCENT_FORMAT: int = None
    __allowFractions: bool = None
    __formatType: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, strict: bool, formatType: int, allowFractions: bool) -> None:
        pass

    def isAllowFractions(self) -> bool:
        pass

    def getFormatType(self) -> int:
        pass

    def isValid3(self, value: str, pattern: str, locale: str) -> bool:
        pass

    def isInRange(self, value: Number, min_: Number, max_: Number) -> bool:
        pass

    def minValue(self, value: Number, min_: Number) -> bool:
        pass

    def maxValue(self, value: Number, max_: Number) -> bool:
        pass

    def _parse(self, value: str, pattern: str, locale: str) -> Any:
        pass

    def _processParsedValue(self, value: Any, formatter: Number) -> Any:
        pass

    def _getFormat(self, pattern: str, locale: str) -> datetime:
        pass

    def _getFormat0(self, pattern: str, locale: str) -> Number:
        pass

    def _determineScale(self, format_: Decimal) -> int:
        pass

    def _getFormat1(self, locale: str) -> Number:
        pass

    # Class Methods End
