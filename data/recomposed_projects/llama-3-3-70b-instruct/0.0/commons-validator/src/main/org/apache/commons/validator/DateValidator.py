from __future__ import annotations

# Imports Begin
from datetime import datetime
from locale import LC_ALL, setlocale
from datetime import datetime
import pytz

# Imports End


class DateValidator:

    # Class Fields Begin
    __DATE_VALIDATOR: "DateValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "DateValidator":
        pass

    def __init__(self) -> None:
        pass

    def isValid0(self, value: str, datePattern: str, strict: bool) -> bool:
        pass

    def isValid1(self, value: str, locale: str) -> bool:
        pass

    # Class Methods End
