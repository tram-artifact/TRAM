from __future__ import annotations

# Imports Begin
from datetime import datetime
from datetime import datetime
import pytz
from locale import LC_ALL, setlocale
from datetime import timezone, timedelta
from datetime import datetime
import locale
from typing import Any
from datetime import datetime
import calendar
from src.main.org.apache.commons.validator.routines.AbstractCalendarValidator import (
    AbstractCalendarValidator,
)

# Imports End


class TimeValidator(AbstractCalendarValidator):

    # Class Fields Begin
    __serialVersionUID: int = None
    __VALIDATOR: "TimeValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "TimeValidator":
        pass

    def __init__(self, strict: bool, timeStyle: int) -> None:
        pass

    @staticmethod
    def TimeValidator1() -> "TimeValidator":
        pass

    def validate0(self, value: str) -> datetime:
        pass

    def validate1(self, value: str, timeZone: timezone) -> datetime:
        pass

    def validate2(self, value: str, pattern: str) -> datetime:
        pass

    def validate3(self, value: str, pattern: str, timeZone: timezone) -> datetime:
        pass

    def validate4(self, value: str, locale: str) -> datetime:
        pass

    def validate5(self, value: str, locale: str, timeZone: timezone) -> datetime:
        pass

    def validate6(self, value: str, pattern: str, locale: str) -> datetime:
        pass

    def validate7(
        self, value: str, pattern: str, locale: str, timeZone: timezone
    ) -> datetime:
        pass

    def compareTime(self, value: datetime, compare: datetime) -> int:
        pass

    def compareSeconds(self, value: datetime, compare: datetime) -> int:
        pass

    def compareMinutes(self, value: datetime, compare: datetime) -> int:
        pass

    def compareHours(self, value: datetime, compare: datetime) -> int:
        pass

    def _processParsedValue(self, value: Any, formatter: datetime) -> Any:
        pass

    # Class Methods End
