from __future__ import annotations

# Imports Begin
from typing import Union
from numbers import Number
from typing import Any
import decimal
import io
from src.main.org.apache.commons.validator.routines.BigDecimalValidator import (
    BigDecimalValidator,
)

# Imports End


class CurrencyValidator(BigDecimalValidator):

    # Class Fields Begin
    __serialVersionUID: int = None
    __VALIDATOR: "CurrencyValidator" = None
    __CURRENCY_SYMBOL: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "BigDecimalValidator":
        pass

    def __init__(self, strict: bool, allowFractions: bool) -> None:
        pass

    @staticmethod
    def CurrencyValidator1() -> "CurrencyValidator":
        pass

    def _parse(self, value: str, formatter: Number) -> Any:
        pass

    # Class Methods End
