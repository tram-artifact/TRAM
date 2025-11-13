from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Union
from locale import LC_ALL, setlocale
from datetime import timezone, timedelta
from typing import Any
from datetime import timezone
from typing import Optional
from datetime import datetime
from typing import Any
from datetime import datetime
import pytz
from numbers import Number
from datetime import datetime
import locale
from calendar import Calendar
from calendar import month_name
from datetime import datetime
from src.main.org.apache.commons.validator.routines.AbstractFormatValidator import (
    AbstractFormatValidator,
)

# Imports End


class AbstractCalendarValidator(AbstractFormatValidator, ABC):

    # Class Fields Begin
    __serialVersionUID: int = None
    __dateStyle: int = None
    __timeStyle: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, strict: bool, dateStyle: int, timeStyle: int) -> None:
        pass

    def isValid3(self, value: str, pattern: str, locale: str) -> bool:
        pass

    def format0(self, value: Any, timeZone: timezone) -> str:
        pass

    def format1(self, value: Any, pattern: str, timeZone: timezone) -> str:
        pass

    def format2(self, value: Any, locale: str, timeZone: timezone) -> str:
        pass

    def format3(self, value: Any, pattern: str, locale: str) -> str:
        pass

    def format4(self, value: Any, pattern: str, locale: str, timeZone: timezone) -> str:
        pass

    def _format5(self, value: object, formatter: Number) -> str:
        pass

    def _parse(self, value: str, pattern: str, locale: str, timeZone: timezone) -> Any:
        pass

    def _processParsedValue(self, value: Any, formatter: Number) -> Any:
        pass

    def _getFormat(self, pattern: str, locale: str) -> datetime:
        pass

    def _getFormat0(self, pattern: str, locale: str) -> Number:
        pass

    def _getFormat1(self, locale: str) -> datetime:
        pass

    def _compare(self, value: datetime, compare: datetime, field: int) -> int:
        pass

    def _compareTime(self, value: datetime, compare: datetime, field: int) -> int:
        pass

    def _compareQuarters(
        self, value: datetime, compare: datetime, monthOfFirstQuarter: int
    ) -> int:
        pass

    def __calculateQuarter(self, calendar: datetime, monthOfFirstQuarter: int) -> int:
        pass

    def __calculateCompareResult(
        self, value: datetime, compare: datetime, field: int
    ) -> int:
        pass

    # Class Methods End
