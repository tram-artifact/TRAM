from __future__ import annotations

# Imports Begin
from abc import ABC
from locale import LC_ALL, setlocale
from typing import Optional
from typing import Any
from typing import Union
from numbers import Number
from datetime import datetime
from decimal import Decimal, InvalidOperation
from locale import setlocale, LC_ALL

# Imports End


class AbstractFormatValidator(ABC):

    # Class Fields Begin
    __serialVersionUID: int = None
    __strict: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, strict: bool) -> None:
        pass

    def isStrict(self) -> bool:
        pass

    def isValid0(self, value: str) -> bool:
        pass

    def isValid1(self, value: str, pattern: str) -> bool:
        pass

    def isValid2(self, value: str, locale: str) -> bool:
        pass

    def isValid3(self, value: str, pattern: str, locale: str) -> bool:
        pass

    def format0(self, value: object) -> str:
        pass

    def format1(self, value: Any, pattern: str) -> str:
        pass

    def format2(self, value: Any, locale: str) -> str:
        pass

    def format3(self, value: Any, pattern: str, locale: str) -> str:
        pass

    def _format4(self, value: Any, formatter: datetime) -> str:
        pass

    def _parse(self, value: str, formatter: Number) -> Any:
        pass

    def _processParsedValue(self, value: Any, formatter: Number) -> Any:
        pass

    def _getFormat(self, pattern: str, locale: str) -> Number:
        pass

    # Class Methods End
