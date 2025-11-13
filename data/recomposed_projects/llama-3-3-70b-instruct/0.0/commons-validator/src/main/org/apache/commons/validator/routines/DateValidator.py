from __future__ import annotations

# Imports Begin
from datetime import date
from datetime import datetime
from locale import LC_ALL, setlocale
from datetime import timezone, timedelta
from datetime import datetime
import pytz
from typing import Union
from abc import ABC
from src.main.org.apache.commons.validator.routines.AbstractCalendarValidator import (
    AbstractCalendarValidator,
)

# Imports End


class DateValidator(AbstractCalendarValidator):

    # Class Fields Begin
    __serialVersionUID: int = None
    __VALIDATOR: "DateValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "DateValidator":
        pass

    def __init__(self, strict: bool, dateStyle: int) -> None:
        pass

    @staticmethod
    def DateValidator1() -> "DateValidator":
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

    def compareDates(
        self, value: datetime, compare: datetime, timeZone: timezone
    ) -> int:
        pass

    def compareWeeks(
        self, value: datetime, compare: datetime, timeZone: timezone
    ) -> int:
        pass

    def compareMonths(
        self, value: datetime, compare: datetime, timeZone: timezone
    ) -> int:
        pass

    def compareQuarters0(
        self, value: datetime, compare: datetime, timeZone: timezone
    ) -> int:
        pass

    def compareQuarters1(
        self,
        value: datetime,
        compare: datetime,
        timeZone: timezone,
        monthOfFirstQuarter: int,
    ) -> int:
        pass

    def compareYears(
        self, value: datetime, compare: datetime, timeZone: timezone
    ) -> int:
        pass

    def _processParsedValue(self, value: object, formatter: ABC) -> object:
        pass

    def __getCalendar(self, value: datetime, timeZone: timezone) -> datetime:
        pass

    # Class Methods End
