from __future__ import annotations

# Imports Begin
from decimal import Decimal
from typing import Union
from numbers import Number
from typing import Any
import decimal
import io
from src.main.org.apache.commons.validator.routines.BigDecimalValidator import (
    BigDecimalValidator,
)

# Imports End


class PercentValidator(BigDecimalValidator):

    # Class Fields Begin
    __serialVersionUID: int = None
    __VALIDATOR: "PercentValidator" = None
    __PERCENT_SYMBOL: str = None
    __POINT_ZERO_ONE: Decimal = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "BigDecimalValidator":
        pass

    def __init__(self, strict: bool) -> None:
        pass

    @staticmethod
    def PercentValidator1() -> "PercentValidator":
        pass

    def _parse(self, value: str, formatter: Number) -> Any:
        pass

    # Class Methods End
