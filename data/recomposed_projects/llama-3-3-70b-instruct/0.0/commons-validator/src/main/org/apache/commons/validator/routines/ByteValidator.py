from __future__ import annotations

# Imports Begin
from typing import Optional
import sys
from locale import LC_ALL, setlocale
from typing import Union
from typing import Any
from numbers import Number
import numpy as np
from src.main.org.apache.commons.validator.routines.AbstractNumberValidator import (
    AbstractNumberValidator,
)

# Imports End


class ByteValidator(AbstractNumberValidator):

    # Class Fields Begin
    __serialVersionUID: int = None
    __VALIDATOR: "ByteValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "ByteValidator":
        pass

    def __init__(self, strict: bool, formatType: int) -> None:
        pass

    @staticmethod
    def ByteValidator1() -> "ByteValidator":
        pass

    def validate0(self, value: str) -> Optional[int]:
        pass

    def validate1(self, value: str, pattern: str) -> Optional[int]:
        pass

    def validate2(self, value: str, locale: str) -> Optional[int]:
        pass

    def validate3(self, value: str, pattern: str, locale: str) -> Union[int, None]:
        pass

    def isInRange0(self, value: int, min_: int, max_: int) -> bool:
        pass

    def isInRange1(self, value: int, min_: int, max_: int) -> bool:
        pass

    def minValue0(self, value: int, min_: int) -> bool:
        pass

    def minValue1(self, value: int, min_: int) -> bool:
        pass

    def maxValue0(self, value: int, max_: int) -> bool:
        pass

    def maxValue1(self, value: int, max_: int) -> bool:
        pass

    def _processParsedValue(self, value: Any, formatter: Number) -> Any:
        pass

    # Class Methods End
